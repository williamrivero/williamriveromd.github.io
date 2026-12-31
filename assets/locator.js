/* Find Kidney Care (/kidney-care/, Dec 2 2026, Dr. Rivero). Source file: edit this, then run
   python3 tools/locator/build_locator.py (it fingerprints this file as assets/locator.<hash>.js).
   The list is the complete, accessible view; the map (MapLibre GL JS, vendored) is an enhancement loaded after first
   paint. Everything runs in the browser: no search logging, and the visitor's location never leaves the device. */
(function () {
  "use strict";
  var cfgEl = document.getElementById("lc-cfg");
  var app = document.getElementById("lc-app");
  if (!cfgEl || !app) return;
  var CFG = JSON.parse(cfgEl.textContent);
  var BASEMAP = CFG.basemap;        // { mode, light, dark, pmtiles?, font, label } (see build_locator.py, TILES)
  var SITE = "https://renalcarematters.com/kidney-care/";
  var COLORS = { P: "#009C9A", G: "#398B39", cluster: "#1F3864", sel: "#C55A11", kt: "#9E32A8", pd: "#299FE5" };   // locked palette
  // PhilHealth Z Benefits kidney facilities (Dec 2 2026): their own layer, a purple diamond (kidney transplant) or a navy
  // square (peritoneal dialysis only); package names exactly as the PhilHealth list heads them
  var ZPKG = { kt: "kidney transplant", kt_post_adult: "post-kidney transplant in adults",
               kt_post_child: "post-kidney transplant in children", pd: "peritoneal dialysis" };
  var NEAR_KM = 25;
  var PRECISE = { facility: 1, building: 1 };
  var RADIUS_M = { street: 300, barangay: 1200, city_center: 3000, municipality: 6000 };
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var phoneMq = window.matchMedia("(max-width: 640px)");

  var $ = function (id) { return document.getElementById(id); };
  var el = {
    q: $("lc-q"), clearSearch: $("lc-search-clear"), near: $("lc-near"), region: $("lc-region"), prov: $("lc-prov"), muni: $("lc-muni"),
    sector: $("lc-sector"), training: $("lc-training"), year: $("lc-year"), prec: $("lc-prec"), clear: $("lc-clear"), area: $("lc-area"),
    count: $("lc-count"), live: $("lc-live"), list: $("lc-list"), card: $("lc-card"), panel: $("lc-panel"),
    msg: $("lc-msg"), mapmsg: $("lc-mapmsg"), map: $("lc-map"), print: $("lc-print"), printBtn: $("lc-printbtn"),
    bar: $("lc-bar"), toast: $("lc-toast"), listhead: $("lc-listhead"), more: $("lc-more"),
    hd: $("lc-hd"), zkt: $("lc-zkt"), zpd: $("lc-zpd")
  };

  // Hospital context: card callbacks keep optional context out of the core data.
  var cardCallbacks = [];
  var META = null, ZMETA = null, ALL = [], ZALL = [], EVERY = [], BYID = {}, today = todayIso();
  var state = { q: "", region: "", prov: "", muni: "", sector: "", year: "", prec: "", training: "", here: null, hereLabel: null, nearMode: false,
                areaOnly: true, results: [], selected: null, hd: true, kt: true, pd: true };
  var map = null, mapReady = false, mapLoading = false, lastFocus = null, panelBounds = null;

  // One service selection drives the list, map, counts, and marker key.
  var about = document.querySelector("#lc-about-tool .lc-about");
  if (about && !$("lc-record-counts")) about.insertAdjacentHTML("beforeend", '<p>PhilHealth counts are accreditation records per program. One facility may offer YAKAP, GAMOT and TB-DOTS: it has one map pin with all its program badges and appears when any of its programs is shown. Record totals can exceed the number of unique facilities. Possible duplicates remain separate.</p>');
  var NHFR_TYPES = ["hospitals","laboratories","blood","ambulance"];
  var TYPE_NAMES = {hd:"Hemodialysis",pd:"PD",kt:"Transplant",yakap:"YAKAP primary care",gamot:"GAMOT providers",tbdots:"TB-DOTS","assist-local":"Financial assistance",hospitals:"Hospitals",laboratories:"Clinical laboratories",blood:"Blood service facilities",ambulance:"Ambulance providers",abtc:"Animal bite centers",hiv:"HIV care hubs",asc:"Ambulatory surgical clinics",cancer:"Cancer screening & care"};
  var FA_NAMES = {dswd:"DSWD office",pcso:"PCSO branch",malasakit:"Malasakit Center",cswdo:"CSWDO/MSWDO",mayor:"Mayor’s office assistance desk",congressional:"Congressional district office"};
  var faSub = {dswd:true,pcso:true,malasakit:true,cswdo:true,mayor:true,congressional:true};
  // Public launch: assistance shares the same service controls on every host.
  var faEnabled = true;
  var geographicNames = new Set();
  function indexGeography(c) {
    [c.c,c.m,c.p,c.r].filter(Boolean).forEach(function(value) {
      var full = expand(value, true);
      geographicNames.add(full);
      var base = full.replace(/\b(?:province|city)\b/g, " ").replace(/\s+/g, " ").trim();
      if (base) geographicNames.add(base);
    });
  }
  var regionLoads = {}, regionIngest = {}, nhfrCounts = {};
  var typeLoads = {}, typeErrors = {}, typeMeta = {}, searchIndexes = {}, indexLoads = {}, homeLookup = [];
  function allowedTypes() { return Object.keys(TYPE_NAMES).filter(function(t) { return t !== "assist-local" || faEnabled; }); }
  function services(c) { return c._services || c.types || (c._type ? [c._type] : c.z ? (hasKT(c) ? ["kt"] : []).concat(hasPD(c) ? ["pd"] : []) : ["hd"]); }
  var hospitalLevels = {}, hospitalKidneyLinks = {}, hospitalInquiryLoad = null;
  // DOH 2025 licensed-hospitals dialysis listing per NHFR hospital, and each Finder dialysis listing's hospital (both ways on the cards).
  var hospitalDialysis = {}, dialysisHospital = {};
  function tagDialysis(c) { if (hospitalDialysis[c.id]) c.hospital_dialysis = hospitalDialysis[c.id]; if (dialysisHospital[c.id]) c.dialysis_hospital = dialysisHospital[c.id]; }
  function isHdInquiry(c) {
    return c.hospital_level === "Level 3" && services(c).indexOf("hd") < 0;
  }
  function loadHospitalInquiries() {
    if (hospitalInquiryLoad) return hospitalInquiryLoad;
    hospitalInquiryLoad = fetchJSON(CFG.hospitalInquiries).then(function(data) {
      hospitalLevels = data.levels; hospitalKidneyLinks = data.kidney_links || {};
      hospitalDialysis = data.dialysis || {}; dialysisHospital = {};
      Object.keys(hospitalDialysis).forEach(function(h) { (hospitalDialysis[h].l || []).forEach(function(l) { dialysisHospital[l[0]] = {id:h, n:hospitalDialysis[h].n}; }); (hospitalDialysis[h].o || []).forEach(function(l) { dialysisHospital[l[0]] = {id:h, n:hospitalDialysis[h].n, c:hospitalDialysis[h].c, other:true}; }); });
      EVERY.forEach(function(c) { if (hospitalLevels[c.id]) c.hospital_level = hospitalLevels[c.id]; [c].concat(c._optional || []).forEach(tagDialysis); });
      data.records.forEach(function(record) {
        if (BYID[record.id]) return;
        var c = normalizeOptional(record, "hospitals"); c.facility_id = c.id; EVERY.push(c); BYID[c.id] = c;
      });
      mergeServices(); refreshSelects(); update({keepMap:true,chunked:true});
    }).catch(function(error) { hospitalInquiryLoad = null; throw error; });
    return hospitalInquiryLoad;
  }
  function located(c) { return typeof c.x === "number" && typeof c.y === "number" && (c._type !== "assist-local" || c.pr === "p"); }
  function badgesHtml(c) { return services(c).map(function(t) { return '<span class="lc-service">' + esc(t === "assist-local" && c._malasakit ? "Malasakit Center" : t === "yakap" ? "YAKAP" : t === "gamot" ? "GAMOT" : t === "asc" ? "Surgical clinic" : t === "abtc" ? "Animal bite center" : t === "hiv" ? "HIV care hub" : t === "cancer" ? "Cancer care" : TYPE_NAMES[t]) + '</span>'; }).join("") + (c.hospital_level ? '<span class="lc-service">' + esc(c.hospital_level) + '</span>' + (/^Level [123]$/.test(c.hospital_level) ? '<span class="lc-service" title="Emergency room: required in every DOH-licensed Level 1 to 3 hospital">ER</span>' : '') : '') + (isHdInquiry(c) ? '<span class="lc-service">Ask about HD</span>' : '') + (function(r) { return r && r.hep && r.hep.length ? '<span class="lc-service" title="Accepts patients with hepatitis ' + esc(r.hep.join(" and ")) + '">Hep ' + esc(r.hep.join("/")) + ' accepted</span>' : ''; })(suppliedRecord(c)); }
  function serviceKey(c) {
    return c._serviceKey || (c._serviceKey = c.n.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, "").trim().replace(/\s+/g," ").replace(/(?:\s+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc))+$/, "") + "|" + (c.c || c.m || "").toLowerCase());
  }
  // Same facility across source lists (Dec 7 2026): one card when the base name and the
  // city/municipality agree, e.g. "X Medical Center - Renal Care Unit" (Angeles City) and
  // "X Medical Center" (City of Angeles). Generic names and pins far apart never merge.
  var FK_ABBR = {ctr:"center",centre:"center",hosp:"hospital",med:"medical",mem:"memorial",gen:"general",st:"saint",sto:"santo",sta:"santa",dr:"doctor",natl:"national",prov:"provincial",dist:"district"};
  function facilityKey(c) {
    if (c._fk !== undefined) return c._fk;
    c._fk = "";
    if (!c.n || /^(ambulance|blood|assist-local)$/.test(c._type || "")) return "";
    var name = String(c.n).split(/\s*\(/)[0], parts = name.split(/\s*[-\u2013\u2014\/]\s*/);
    if (parts.length > 1 && /hospital|medical cent|medical ctr|infirmary|health cent|polyclinic/i.test(parts[0]) &&
        /unit|renal|dialysis|kidney|bite|abtc|tb|dots|treatment|wellness|clinic|section|department|ward|pharmacy|botika|laboratory/i.test(parts.slice(1).join(" "))) name = parts[0];
    var n = fold(name).split(" ").map(function(w) { return FK_ABBR[w] || w; }).join(" ")
      .replace(/^the /, "").replace(/(?: (?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc|opc))+$/, "")
      .replace(/ (?:renal care|dialysis|hemodialysis|kidney) (?:unit|center|section|department)$/, "")
      // Service-desk suffixes name a part of the same facility (Dec 7 2026).
      .replace(/ (?:animal bite (?:treatment )?(?:center|clinic)(?: abtc)?|abtc|konsulta(?: center)?|pharmacy|ppmd unit|tb dots(?: center)?|dots center)$/, "").trim();
    if (n.length < 12 || n.split(" ").length < 2 || /^(barangay|brgy|bhs|bhc|purok|sitio) /.test(n) ||
        /^(rural health unit|city health office|municipal health office|main health center|health center|botika ng barangay)( [ivx0-9]+)?$/.test(n)) return "";
    var city = fold(String(c.c || c.m || "").split(",")[0]).replace(/ capital$/, "").replace(/^(city|municipality) of /, "").replace(/ city$/, "").trim();
    if (!city) return "";
    return (c._fk = n + "|" + city);
  }
  function pinRank(c) { return isPrecise(c) ? 4 : c.q === "street" ? 3 : c.q === "barangay" ? 2 : 1; }
  function kmApart(a, b) {
    var dy = (a.y - b.y) * 111, dx = (a.x - b.x) * 111 * Math.cos(a.y * Math.PI / 180);
    return Math.sqrt(dx * dx + dy * dy);
  }
  function nearEnough(a, b) {
    if (!located(a) || !located(b)) return true;
    var dy = (a.y - b.y) * 111, dx = (a.x - b.x) * 111 * Math.cos(a.y * Math.PI / 180);
    return dx * dx + dy * dy <= 25;
  }
  // Reported facility pins (data/locator/facility-pins.json): every listed record gets the exact pin and one shared card key.
  var PINS = {};
  (CFG.pins || []).forEach(function(p) { p.ids.forEach(function(id) { PINS[id] = p; }); });
  if (CFG.ovPins) CFG.ovPins.p.forEach(function(r, i) {
    var p = { group: "ov|" + r[2], x: r[0], y: r[1], label: CFG.ovPins.label, checked: CFG.ovPins.checked, web: (CFG.ovPins.w || {})[i] };
    for (var j = 2; j < r.length; j++) PINS[r[j]] = p;
  });
  function applyPin(c) {
    // A hospital's dialysis unit (DOH 2025 license add-on, facility_id = the NHFR hospital) shares the hospital's reported pin (Dec 20 2026).
    var p = PINS[c.id] || (c.facility_id && PINS[c.facility_id]);
    if (!p || c._pinned) return;
    if (typeof p.x === "number") { c.x = p.x; c.y = p.y; c.q = "building"; c.pr = "p"; c.source_kind = "reported"; c.label = p.label; c.checked = p.checked; }
    if (p.web && !c.public_website && !c.website) c.ov_website = p.web;
    c._nameFk = facilityKey(c); c._fk = "pin|" + p.group; c._pinned = true;
  }
  // Merging is rebuilt from every single listing each time, in a fixed order, so one facility gets the same card
  // whichever service loaded first (William, Dec 20 2026: Dr. Fe del Mundo showed as a dialysis pin only, and its
  // hospital, dialysis and GAMOT listings joined or split depending on load order). Fields a merge overwrites are
  // restored from each listing's own values first.
  var OWN_FIELDS = ["x","y","q","pr","record_ids","zp","ov_website","hospital_level","_h"], MERGE_RANK = {hospitals:1,laboratories:2,blood:3,ambulance:4,yakap:5,gamot:6,tbdots:7,"assist-local":9};
  var malasakitIds = new Set(), malasakitBadges = [];
  function ownListing(c) {
    if (!c._own) { c._own = {}; OWN_FIELDS.forEach(function(k) { c._own[k] = c[k]; }); return c; }
    OWN_FIELDS.forEach(function(k) { if (c._own[k] === undefined) delete c[k]; else c[k] = c._own[k]; });
    if (hospitalLevels[c.id]) c.hospital_level = hospitalLevels[c.id];
    delete c._optional; delete c._services; delete c._coordinateId; delete c._zRecord; delete c._malasakit;
    return c;
  }
  function markMalasakit(hospital, badge) {
    malasakitIds.add(hospital.id);
    if (badge) { badge._badgeOf = hospital.id; malasakitBadges.push(badge); hospital._optional = (hospital._optional || []).concat(badge); }
    hospital._services = Array.from(new Set(services(hospital).concat(["assist-local"]))); hospital._malasakit = true;
  }
  function mergeRank(c) { return !c._type ? 0 : MERGE_RANK[c._type] || 8; }
  function mergeServices() {
    searchNarrow = null;
    var identities = {}, merged = [], listings = [], listed = {}, place = {};
    EVERY.forEach(function(lead, i) { [lead].concat(lead._optional || []).forEach(function(r) { if (!listed[r.id] && !r._badgeOf) { listed[r.id] = true; place[r.id] = i; listings.push(r); } }); });
    listings.forEach(ownListing);
    EVERY = listings.sort(function(a, b) { return mergeRank(a) - mergeRank(b) || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0); });
    EVERY.forEach(applyPin);
    EVERY.forEach(function(c) { if (c._pinned && c._own) ["x","y","q","pr","ov_website"].forEach(function(k) { c._own[k] = c[k]; }); });
    // A name repeated inside one list in one city is a chain (several branches); those join other lists only by distance.
    var fkSeen = {}, chainFk = {};
    EVERY.forEach(function(c) {
      var fk = facilityKey(c); if (!fk) return;
      var k = fk + "#" + (/^nhfr-/.test(c.id) ? "nhfr:" : "") + (c._type || (c.z ? "z" : "fdc"));
      if (fkSeen[k]) chainFk[fk] = true; else fkSeen[k] = true;
    });
    // Cards by facility name: several same-name cards can exist far apart (a hospital and a same-name clinic in
    // another town); a listing joins the nearest one within reach, not just the first one seen.
    var byName = {};
    function addNamed(fk, card) {
      [fk].concat(/^pin\|/.test(fk) ? [] : ["B|" + fk.split("|")[0]]).forEach(function(k) { var list = byName[k] || (byName[k] = []); if (list.indexOf(card) < 0) list.push(card); });
    }
    // Same hospital name, town written two ways ("Pozorubio"/"Pozorrubio", "Tondo I/II"/"Tondo, Manila"): join only at the same spot.
    function sameSpotNamed(fk, c) {
      var base = fk.split("|")[0];
      if (/^pin\|/.test(fk) || chainFk[fk] || !/hospital|medical|infirmary|doctors|health|clinic|cent(er|re)/.test(base) || !located(c)) return null;
      var hit = null;
      (byName["B|" + base] || []).forEach(function(card) { if (!hit && located(card) && kmApart(card, c) <= 0.15) hit = card; });
      return hit;
    }
    function swapNamed(from, to) { Object.keys(byName).forEach(function(k) { var list = byName[k], i = list.indexOf(from); if (i < 0) return; if (list.indexOf(to) < 0) list[i] = to; else list.splice(i, 1); }); }
    function phoneTails(r) { return (String(r.phone || "").replace(/[^0-9\/]/g, "").match(/[0-9]{7,}/g) || []).map(function(n) { return n.slice(-7); }); }
    function streetWords(r) { return fold(r.s || r._publishedAddress || "").split(" ").filter(function(w) { return w.length > 2; }); }
    function sameContact(card, c) {
      var mine = phoneTails(c), words = streetWords(c);
      return [card].concat(card._optional || []).some(function(r) {
        if (mine.length && phoneTails(r).some(function(t) { return mine.indexOf(t) >= 0; })) return true;
        var theirs = streetWords(r); if (!words.length || !theirs.length) return false;
        return words.filter(function(w) { return theirs.indexOf(w) >= 0; }).length / Math.min(words.length, theirs.length) >= 0.6;
      });
    }
    function nearestNamed(fk, c) {
      var best = null, bestKm = Infinity;
      (byName[fk] || []).forEach(function(card) {
        if (!nearEnough(card, c)) return;
        // Branches of one chain often share a city pin; the branch with the same phone or street wins the tie.
        var km = (located(card) && located(c) ? kmApart(card, c) : 99) - (sameContact(card, c) ? 5 : 0);
        if (!best || km < bestKm) { best = card; bestKm = km; }
      });
      return best;
    }
    function absorb(lead, other) {
      lead._optional = (lead._optional || []).concat([other].concat(other._optional || [])).filter(function(record,i,rows) { return record.id !== lead.id && rows.findIndex(function(v) { return v.id === record.id; }) === i; });
      lead._services = Array.from(new Set(services(lead).concat(services(other))));
      lead._h = (lead._h || hay(lead)) + " " + (other._h || hay(other));
      if (!lead.hospital_level && other.hospital_level) lead.hospital_level = other.hospital_level;
      if (!lead.ov_website && other.ov_website && !lead.public_website) lead.ov_website = other.ov_website;
      if (!lead._zRecord) lead._zRecord = other.z ? other : other._zRecord;
      if (!lead._zRecord) delete lead._zRecord;
      if (located(other) && (!located(lead) || pinRank(other) > pinRank(lead))) { lead.x = other.x; lead.y = other.y; lead.q = other.q; lead.pr = other.pr; lead._coordinateId = other._coordinateId || other.id; }
      lead.record_ids = Object.assign({}, other.record_ids || {}, lead.record_ids || {});
      lead.zp = Array.from(new Set((lead.zp || []).concat(other.zp || [])));
      merged.splice(merged.indexOf(other), 1);
      Object.keys(identities).forEach(function(k) { if (identities[k] === other) identities[k] = lead; });
      swapNamed(other, lead);
      return lead;
    }
    EVERY.forEach(function(c) {
      var key = c.facility_id || (/^(hospitals|laboratories|blood|ambulance)$/.test(c._type) ? c.id : c._pending ? c.id : c.ukey || serviceKey(c));
      if (c.ukey_ambiguous && !c.facility_id) key = c.id;
      var fk = facilityKey(c), old = identities[c.f] || identities[key];
      var near = fk && nearestNamed(fk, c);
      // A reported pin also keeps its name key: same-name listings within 1 km join it.
      if (!near && c._nameFk) { near = nearestNamed(c._nameFk, c); if (near && located(near) && located(c) && kmApart(near, c) > 1) near = null; }
      if (!near && (c._nameFk || fk)) near = sameSpotNamed(c._nameFk || fk, c);
      if (!old && near) {
        old = near;
        // Name matching joins different lists; two listings in the same list stay separate (chain branches) unless the street matches.
        var base = function(r) { return (/^nhfr-/.test(r.id) ? "nhfr:" : "") + (r._type || (r.z ? "z" : "fdc")); }, mine = base(c);
        if (!c._pinned && mine === "gamot" && !/hospital|medical|health|clinic|infirmary|cent(er|re)|doctors|rhu/i.test(c.n) && [old].concat(old._optional || []).some(function(r) { return base(r) === mine; }) && !(old.s && c.s && fold(old.s) === fold(c.s))) old = null;
      }
      // Same name, different street: branches are far apart, the same hospital is close (William, Dec 7 2026). Across lists,
      // listings within 1 km join, and so do farther ones when one pin is only a city or barangay point. Within one list
      // they join only at the same spot (200 m), never in the PhilHealth dialysis list, where every row is its own accreditation.
      if (old && !c._pinned && !c.facility_id && !c.f && !c.zf && old.s && c.s && fold(old.s) !== fold(c.s)) {
        var listOf = function(r) { return (/^nhfr-/.test(r.id) ? "nhfr:" : "") + (r._type || (r.z ? "z" : "fdc")); }, myList = listOf(c);
        var sameList = [old].concat(old._optional || []).some(function(r) { return listOf(r) === myList; });
        var apart = located(old) && located(c) ? kmApart(old, c) : Infinity;
        var split = sameList ? !(myList !== "fdc" && apart <= 0.2 && Math.min(pinRank(old), pinRank(c)) >= 2)
                             : apart > 1 && (Math.min(pinRank(old), pinRank(c)) > 2 || chainFk[fk]);
        if (split) { key += "|" + fold(c.s); old = identities[key]; }
      }
      if (!old && c.zf) old = identities[c.zf];
      // One listing can tie two cards together: the hospital record's id matches its dialysis unit's facility_id
      // while its name matches the Z Benefits, YAKAP or GAMOT listing. Join both cards so the result never
      // depends on which list loaded first (Dec 20 2026).
      var named = near;
      if (old && named && named !== old && merged.indexOf(named) >= 0 && nearEnough(named, c) && (!chainFk[fk] || located(named) && located(c) && kmApart(named, c) <= 0.2)) {
        var first = merged.indexOf(named) < merged.indexOf(old) ? named : old;
        old = absorb(first, first === named ? old : named);
      }
      if (old && c._pinned && old._pinned && c._type === "hospitals" && old._type !== "hospitals") {
        // A reported pin's card is led by the DOH hospital record (license, level, address, phones).
        var rows = [old].concat(old._optional || [], c._optional || []);
        c._optional = rows.filter(function(record,i) { return record.id !== c.id && rows.findIndex(function(v) { return v.id === record.id; }) === i; });
        c._services = Array.from(new Set(services(c).concat(services(old))));
        c._h = hay(c) + " " + (old._h || hay(old));
        c.record_ids = Object.assign({}, old.record_ids || {}, c.record_ids || {});
        c.zp = Array.from(new Set((c.zp || []).concat(old.zp || [])));
        if (!c.hospital_level && old.hospital_level) c.hospital_level = old.hospital_level;
        if (!c.ov_website && old.ov_website && !c.public_website) c.ov_website = old.ov_website;
        if (old._zRecord) c._zRecord = old._zRecord;
        merged[merged.indexOf(old)] = c;
        Object.keys(identities).forEach(function(k) { if (identities[k] === old) identities[k] = c; });
        swapNamed(old, c);
        rows.forEach(function(record) { BYID[record.id] = c; });
        identities[key] = c; identities[c.id] = c; BYID[c.id] = c;
        if (fk) addNamed(fk, c); if (c._nameFk) addNamed(c._nameFk, c);
        return;
      }
      if (old) {
        if (c.hospital_level) old.hospital_level = c.hospital_level;
        if (!old.ov_website && c.ov_website && !old.public_website) old.ov_website = c.ov_website;
        if (c.z) old._zRecord = c;
        old._optional = (old._optional || []).concat([c].concat(c._optional || [])).filter(function(record,i,rows) { return record.id !== old.id && rows.findIndex(function(v) { return v.id === record.id; }) === i; });
        old._services = Array.from(new Set(services(old).concat(services(c))));
        old._h = (old._h || hay(old)) + " " + (c._h || hay(c));
        if (!(old._type === "hospitals" && c.facility_id === old.id) && located(c) && (!located(old) || pinRank(c) > pinRank(old) || pinRank(c) === pinRank(old) && c.id < (old._coordinateId || old.id))) { old.x = c.x; old.y = c.y; old.q = c.q; old.pr = c.pr; old._coordinateId = c.id; }
        old.record_ids = Object.assign({}, old.record_ids || {}, c.record_ids || {});
        old.zp = Array.from(new Set((old.zp || []).concat(c.zp || [])));
        identities[c.id] = old; BYID[c.id] = old;
        // Keep the joined listing's own key too, so a listing that names it (a hospital id) finds this card.
        if (!identities[key]) identities[key] = old;
        if (fk) addNamed(fk, old);
        if (c._nameFk) addNamed(c._nameFk, old);
      } else { c._services = services(c); identities[key] = c; identities[c.id] = c; if (fk) addNamed(fk, c); if (c._nameFk) addNamed(c._nameFk, c); merged.push(c); }
    });
    // Keep the list's existing order (region, province, town, name at boot; new listings after).
    var at = function(c) { return [c].concat(c._optional || []).reduce(function(m, r) { return Math.min(m, place[r.id]); }, Infinity); };
    merged.forEach(function(c) { c._at = at(c); if (!c._h) c._h = hay(c); });
    EVERY = merged.sort(function(a, b) { return a._at - b._at; });
    EVERY.forEach(function(c) { BYID[c.id] = c; (c._optional || []).forEach(function(r) { BYID[r.id] = c; }); });
    malasakitIds.forEach(function(id) { var hospital = BYID[id]; if (hospital) { hospital._services = Array.from(new Set(services(hospital).concat(["assist-local"]))); hospital._malasakit = true; } });
    malasakitBadges.forEach(function(badge) { var hospital = BYID[badge._badgeOf]; if (hospital) { hospital._optional = (hospital._optional || []).concat(badge); BYID[badge.id] = badge; } });
  }
  function readShow() {
    var params = new URLSearchParams(location.search), chosen = params.has("show") ? params.get("show").split(",") : ["hd","pd","kt"];
    allowedTypes().forEach(function(t) { state[t] = chosen.indexOf(t) >= 0 || t === "assist-local" && chosen.indexOf("fa") >= 0; });
  }
  var idleJobs = {};
  function idleJob(key, fn) {
    if (idleJobs[key]) { if (window.cancelIdleCallback) cancelIdleCallback(idleJobs[key]); else clearTimeout(idleJobs[key]); }
    idleJobs[key] = (window.requestIdleCallback || function(cb) { return setTimeout(cb, 80); })(function() { delete idleJobs[key]; fn(); }, {timeout:250});
  }
  function writeShow() { writeShowNow(); }
  function writeShowNow() {
    var url = new URL(location.href); url.searchParams.set("show", allowedTypes().filter(function(t) { return state[t]; }).join(","));
    history.replaceState(history.state, "", url.pathname + url.search + url.hash);
  }
  // History entries for drawers/cards describe presentation, never a new search.
  // Track the leaving entry too: popstate exposes only the arriving state.
  var currentHistory = history.state, uiHistoryPop = false, videoHistoryPop = false;
  document.addEventListener("keydown", function(event) { if (document.querySelector("#vid-lb.open,#rc-appearance:not([hidden])")) event.rcmFrontDialog = true; }, true);
  function isUIHistory(entry) { return !!(entry && (entry.lcDrawer || entry.lcTile || entry.lcExpanded || entry.lcLookup)); }
  ["pushState", "replaceState"].forEach(function(method) {
    var native = history[method];
    history[method] = function(entry, title, href) {
      if (method === "pushState" && isUIHistory(entry)) {
        writeShowNow();
        var url = new URL(href || location.href, location.href);
        url.searchParams.set("show", allowedTypes().filter(function(t) { return state[t]; }).join(","));
        href = url.pathname + url.search + url.hash;
      }
      var result = native.call(history, entry, title, href);
      currentHistory = entry;
      return result;
    };
  });
  window.addEventListener("popstate", function(event) {
    videoHistoryPop = !!(currentHistory && currentHistory.vlb);
    event.rcmVideoPop = videoHistoryPop;
    uiHistoryPop = isUIHistory(currentHistory) || isUIHistory(event.state);
    currentHistory = event.state;
  }, true);
  function restoreShowHistory(event) {
    var params = new URLSearchParams(location.search);
    if (uiHistoryPop || !params.has("show")) {
      writeShowNow();
      return;
    }
    var chosen = params.get("show").split(",").filter(function(t) { return allowedTypes().indexOf(t) >= 0; }).sort().join(",");
    var active = allowedTypes().filter(function(t) { return state[t]; }).sort().join(",");
    if (chosen === active) return;
    var memory = event.state && event.state.lcList;
    if (memory) { listMemory = memory; ["q","region","prov","muni","sector","year","prec","training"].forEach(function(key) { state[key] = memory[key] || ""; if (el[key]) el[key].value = state[key]; }); }
    readShow();
    allowedTypes().forEach(function(t) { if (state[t]) loadType(t); });
    update();
    if (!state.selected) restoreList();
  }
  function setTypes(types, only) {
    if (only) allowedTypes().forEach(function(t) { state[t] = false; });
    types.forEach(function(t) { if (allowedTypes().indexOf(t) >= 0) { state[t] = true; loadType(t); } });
    if (state.q) loadIndexes();
    writeShow(); refreshSelects(); update();
  }
  function fullRecords(data) { return Array.isArray(data) ? data : data.records || data.c || data.providers || data.offices || data.index || data.rows || []; }
  function normalizeOptional(record, type) {
    var c = Object.assign({}, record);
    if (hospitalLevels[c.id]) c.hospital_level = hospitalLevels[c.id];
    tagDialysis(c);
    c._raw = record; c.g = record.sector || (/government|public/i.test(record.ownership || "") ? "G" : /private/i.test(record.ownership || "") ? "P" : null);
    c._type = type; c._publishedAddress = c.a; c.s = c.a; c.a = null; c.m = c.c; c.q = c.precision || (c.pr === "p" ? "facility" : "city_center");
    c._sub = c.sub || c.subtype || c.office_type || c.kind || c.type || "cswdo";
    if (/mswdo|social|cswdo/i.test(c._sub)) c._sub = "cswdo";
    if (/mayor/i.test(c._sub)) c._sub = "mayor";
    if (/district|congress/i.test(c._sub)) c._sub = "congressional";
    if (!c.ukey && type !== "assist-local") c.ukey = serviceKey(c);
    indexGeography(c); c._name = displayName(c); c._h = hay(c); return c;
  }
  function fetchJSON(url, priority) { return fetch(url, {priority:priority || "auto"}).then(function(r) { if (!r.ok) throw new Error("Data unavailable"); return r.json(); }); }
  var detailLoads = {}, compactMeta = {}, searchAddresses = {};
  function decodeCompact(data) {
    if (data.v !== 1) return fullRecords(data);
    return data.records.map(function(row) {
      return Object.assign({id:row[0],n:row[1],c:data.strings[row[2]],p:data.strings[row[3]],r:data.strings[row[4]],x:row[5],y:row[6],pr:row[7],phone:row[8] || null,type:data.type,_pending:true}, row[9] || {}, row[10] || {}, row[11] || {});
    });
  }
  function detailShard(id) {
    var value = 2166136261;
    for (var i = 0; i < id.length; i++) value = Math.imul(value ^ id.charCodeAt(i), 16777619) >>> 0;
    return value % 64;
  }
  function loadDetails(c) {
    if (!c._pending) return Promise.resolve(c);
    var manifest = compactMeta[c._type], file = manifest && manifest.details[detailShard(c.id)];
    if (!file) return Promise.reject(new Error("Detail manifest unavailable"));
    var url = "/kidney-care/data/" + c._type + "/" + file;
    if (!detailLoads[url]) detailLoads[url] = fetchJSON(url).catch(function(error) { delete detailLoads[url]; throw error; });
    return detailLoads[url].then(function(data) {
      var raw = data.records.find(function(row) { return row.id === c.id; });
      if (!raw) throw new Error("Record missing from detail shard: " + c.id);
      var linked = { _services:c._services, _optional:c._optional };
      if (c._coordinateId) ["x","y","q","pr","_coordinateId"].forEach(function(key) { linked[key] = c[key]; });
      var full = normalizeOptional(raw,c._type);
      // The full listing replaces the compact one's own values; a reported pin keeps its coordinates.
      if (c._own) OWN_FIELDS.forEach(function(k) { if (!(c._pinned && /^(x|y|q|pr|ov_website)$/.test(k))) c._own[k] = full[k]; });
      if (c._pinned) ["x","y","q","pr"].forEach(function(k) { delete full[k]; });
      Object.assign(c, full, linked); c._pending = false;
      return c;
    });
  }
  // Weather, transport, places to stay and "Near this center" live inside the card's details section. Loading a
  // listing's full details (YAKAP, GAMOT, TB-DOTS, laboratories, blood, ambulance) rewrote that section and dropped
  // them (William, Dec 14 2026: "the same types of information ... in other facility types"); keep them across the rewrite.
  function keepCardSlots(slot, apply) {
    var trips = Array.from(slot.querySelectorAll(".lc-weather-card:not(.lc-weather-near),.lc-transport-card,.lc-lodging-card")).filter(function(node) { return !node.closest("details.lc-near-item"); });
    var near = slot.querySelector(".lc-expanded-context");
    if (near && !near.childNodes.length) near = null;
    trips.forEach(function(node) { node.remove(); }); if (near) near.remove();
    apply();
    var fresh = slot.querySelector(".lc-expanded-context");
    if (near) { if (fresh) fresh.replaceWith(near); else slot.appendChild(near); fresh = near; }
    trips.forEach(function(node) { if (fresh) fresh.before(node); else slot.appendChild(node); });
  }
  function hydrateDetails(c) {
    if (!c._pending) return;
    c._detailError = false;
    loadDetails(c).then(function() {
      document.querySelectorAll('[data-detail-id="' + c.id + '"]').forEach(function(slot) {
        var template = document.createElement("template"); template.innerHTML = optionalCard(c);
        var replacement = template.content.querySelector('[data-detail-id]');
        if (replacement) keepCardSlots(slot, function() { slot.replaceChildren.apply(slot, Array.from(replacement.childNodes)); });
      });
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { slot.outerHTML = panelActions(c); });
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { var header = slot.previousElementSibling; if (header && header.matches('.lc-panel-header')) header = header.querySelector('.lc-facility-header'); if (header && header.matches('.lc-facility-header')) { var expanded = header.closest('.lc-expanded-dialog'), favoriteFocus = header.contains(document.activeElement) && document.activeElement.matches("[data-favorite-id]"); header.outerHTML = editorialHeader(c); if (favoriteFocus) { var restoredHeader = slot.previousElementSibling; if (restoredHeader && restoredHeader.matches(".lc-panel-header")) restoredHeader = restoredHeader.querySelector(".lc-facility-header"); var star = restoredHeader && restoredHeader.querySelector("[data-favorite-id]"); if (star) star.focus({preventScroll:true}); } if (expanded) expanded.querySelector('.lc-cn').id = 'lc-expanded-name'; } });
      if (typeof renderWindow === "function") renderWindow(true);
      cardTemplates.clear();
    }).catch(function() {
      c._detailError = true; cardTemplates.clear();
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { slot.outerHTML = panelActions(c); });
      document.querySelectorAll('[data-detail-id="' + c.id + '"]').forEach(function(slot) { keepCardSlots(slot, function() { slot.innerHTML = '<p role="status">Details couldn&#39;t load. Try again</p><button type="button" class="lc-btn" data-act="retry-details" data-id="' + esc(c.id) + '">Retry</button>'; }); });
    });
  }
  function firstRegion() {
    var point = state.here ? {lng:state.here.x,lat:state.here.y} : map && map.getCenter ? map.getCenter() : {lng:121,lat:14.6};
    return point.lat > 14.3 && point.lat < 14.9 && point.lng > 120.8 && point.lng < 121.2 ? "NCR" : point.lat >= 12.5 ? "Luzon" : point.lat >= 9.3 ? "Visayas" : "Mindanao";
  }
  var kidneyManifestLoad = null, countsBoot = false;
  function loadKidney(type) {
    if (typeLoads[type]) return typeLoads[type];
    delete typeErrors[type];
    if (!kidneyManifestLoad) kidneyManifestLoad = fetchJSON(CFG.kidneyManifest || "/kidney-care/data/kidney-lazy-manifest.json", "high").catch(function(error) { kidneyManifestLoad = null; throw error; });
    typeLoads[type] = kidneyManifestLoad.then(function(manifest) {
      return Promise.all([fetchJSON("/kidney-care/data/" + manifest.layers[type].file, "high"), type === "hd" ? loadHospitalInquiries() : Promise.resolve()]).then(function(values) { return values[0]; });
    }).then(function(data) {
      META = data.meta; ZMETA = META.z || ZMETA;
      (META.name_acronyms || []).forEach(function(t) { acronyms.add(t); });
      typeMeta[type] = META;
      var records = (data.c || []).concat(data.z || []);
      records.forEach(function(c) {
        if (BYID[c.id]) return;
        if (hospitalKidneyLinks[c.id]) c.facility_id = hospitalKidneyLinks[c.id];
        tagDialysis(c);
        c._drivePrecision = c.q; indexGeography(c);
        if (c.n !== c.n.toUpperCase()) (c.n.match(/\b[A-Z]{2,6}\b/g) || []).forEach(function(t) { acronyms.add(t); });
        c._name = displayName(c); c._h = hay(c); EVERY.push(c); BYID[c.id] = c;
      });
      mergeServices(); EVERY.forEach(function(c) { BYID[c.id] = c; });
      var order = function(c) { var i = META.regions.indexOf(c.r); return i < 0 ? 99 : i; };
      EVERY.sort(function(a,b) { return order(a) - order(b) || (a.p < b.p ? -1 : a.p > b.p ? 1 : 0) || (a.m < b.m ? -1 : a.m > b.m ? 1 : 0) || (a.n < b.n ? -1 : a.n > b.n ? 1 : 0); });
      refreshSelects(); update({keepMap:true,chunked:true});
    }).catch(function() { typeErrors[type] = "Data unavailable. Try again."; delete typeLoads[type]; }).finally(function() { showStatus(); });
    return typeLoads[type];
  }
  function loadType(type, point) {
    if (/^(hd|pd|kt)$/.test(type)) return loadKidney(type);
    if (!/^(yakap|gamot|tbdots|abtc|hiv|asc|cancer|assist-local|hospitals|laboratories|blood|ambulance)$/.test(type) || typeLoads[type]) return typeLoads[type];
    var conf = (CFG.optional || {})[type] || {};
    delete typeErrors[type];
    typeLoads[type] = (type === "hospitals" ? loadHospitalInquiries() : Promise.resolve()).then(function() { return fetchJSON(conf.data || "/kidney-care/data/" + type + "/" + type + (type === "tbdots" || NHFR_TYPES.indexOf(type) >= 0 ? "-first" : "") + ".json", "high"); }).then(function(data) {
      typeMeta[type] = data.meta || {};
      if (type === "assist-local") homeLookup = data.lookup || [];
      function ingest(payload) {
        delete typeErrors[type];
        decodeCompact(payload).forEach(function(record) { if (BYID[record.id]) return; var c = normalizeOptional(record,type); EVERY.push(c); BYID[c.id] = c; });
        mergeServices(); EVERY.forEach(function(c) { BYID[c.id] = c; }); refreshSelects(); update({keepMap:true,chunked:true});
      }
      if (!data.regions) { ingest(data); return; }
      compactMeta[type] = data;
      if (NHFR_TYPES.indexOf(type) >= 0) { regionIngest[type] = ingest; return loadNeededRegions(type, point); }
      var first = firstRegion(), root = "/kidney-care/data/" + type + "/";
      return fetchJSON(root + data.regions[first], "high").then(function(payload) {
        ingest(payload);
        idleJob("compact-rest-" + type, function() {
          Object.keys(data.regions).filter(function(region) { return region !== first; }).forEach(function(region) {
            fetchJSON(root + data.regions[region]).then(ingest).catch(function() { typeErrors[type] = "Some regions unavailable. Reload to retry."; showStatus(); });
          });
        });
      });
    }).catch(function() { typeErrors[type] = "Data unavailable. Try again."; delete typeLoads[type]; }).finally(function() { update({keepMap:true,chunked:true}); });
    if (type === "assist-local") loadNational();
    showStatus(); return typeLoads[type];
  }
  // Coarse region anchors prioritize downloads; they never supply facility coordinates.
  var REGION_ANCHORS = [["NCR",121,14.6],["CAR)",120.8,17.1],["MIMAROPA",119.5,11],["NIR)",123,10.2],["BARMM",124.2,7],["REGION I (",120.5,16.5],["REGION II (",121.7,17],["REGION III (",120.8,15.2],["REGION IV-A",121.3,14.1],["REGION V (",123.5,13.3],["REGION VI (",122.5,11],["REGION VII (",123.8,10.1],["REGION VIII (",125,11.5],["REGION IX (",122.5,7.5],["REGION X (",124.7,8.3],["REGION XI (",125.6,7.2],["REGION XII (",124.7,6.5],["REGION XIII (",125.6,8.9]];
  function regionKey(value) {
    var text = fold(value);
    if (/\bncr\b|national capital/.test(text)) return "ncr";
    if (/\bcar\b|cordillera/.test(text)) return "car";
    if (/barmm|bangsamoro/.test(text)) return "barmm";
    if (/mimaropa|region iv b/.test(text)) return "mimaropa";
    if (/\bnir\b|negros island/.test(text)) return "nir";
    if (/caraga/.test(text)) return "region xiii";
    var roman = /\bregion (iv a|[ivx]+)\b/.exec(text);
    return roman ? "region " + roman[1] : text;
  }
  function neededRegions(type, point) {
    var manifest = compactMeta[type], keys = Object.keys(manifest.regions);
    if (state.region) { var exact = keys.filter(function(k) { return regionKey(k) === regionKey(state.region) || ((manifest.activation_groups || {})[k] || []).some(function(value) { return regionKey(value) === regionKey(state.region); }); }); if (exact.length) return exact; }
    if (state.prov || state.muni) {
      var geographicRegions = new Set();
      EVERY.forEach(function(c) {
        if ((!state.prov || fold(c.p) === fold(state.prov)) && (!state.muni || fold(c.m || c.c) === fold(state.muni))) geographicRegions.add(regionKey(c.r));
      });
      var geographicKeys = keys.filter(function(k) { return geographicRegions.has(regionKey(k)) || ((manifest.activation_groups || {})[k] || []).some(function(value) { return geographicRegions.has(regionKey(value)); }); });
      if (geographicKeys.length) return geographicKeys;
    }
    if (state.q && searchIndexes[type]) {
      var tokens = expand(state.q, true).split(" ").filter(Boolean), regions = new Set();
      searchIndexes[type].forEach(function(row) {
        var text = " " + expand(geographicNames.has(tokens.join(" ")) ? [row[2],row[4],row[5],expand(row[8], true) === tokens.join(" ") ? row[8] : "",row[9]].join(" ") : row.slice(1).flat().join(" "));
        if (tokens.every(function(t) { return text.indexOf(" " + t) >= 0; })) regions.add(row[5]);
      });
      if (regions.size) return keys.filter(function(k) { return regions.has(k) || (manifest.activation_groups && manifest.activation_groups[k] || []).some(function(r) { return regions.has(r); }); });
    }
    if (keys.indexOf("NCR") >= 0) {
      var p = point || (state.here ? {lng:state.here.x,lat:state.here.y} : map && map.getCenter ? map.getCenter() : {lng:121,lat:14.6});
      return [p.lat > 14.3 && p.lat < 14.9 && p.lng > 120.8 && p.lng < 121.2 ? "NCR" : p.lat >= 12.5 ? "Luzon" : p.lat >= 9.3 ? "Visayas" : "Mindanao"];
    }
    point = point || (state.here ? {lng:state.here.x,lat:state.here.y} : map && map.getCenter ? map.getCenter() : {lng:121,lat:14.6});
    return keys.slice().sort(function(a,b) {
      function distance(key) { var anchor = REGION_ANCHORS.find(function(v) { return key.indexOf(v[0]) >= 0; }); return anchor ? Math.pow(anchor[1]-point.lng,2)+Math.pow(anchor[2]-point.lat,2) : Infinity; }
      return distance(a)-distance(b);
    }).slice(0,1);
  }
  function loadNeededRegions(type, point, regions) {
    if (!regionIngest[type]) return Promise.resolve();
    return (regions || neededRegions(type,point)).reduce(function(chain,region) { return chain.then(function() {
      var key = type + "/" + region;
      if (!regionLoads[key]) regionLoads[key] = fetchJSON("/kidney-care/data/" + type + "/" + compactMeta[type].regions[region], "high").then(regionIngest[type]).catch(function(error) { delete regionLoads[key]; typeErrors[type] = "Some regions unavailable. Try again."; throw error; });
      return regionLoads[key];
    }); },Promise.resolve()).then(function() { queueVisibleRegions(type); });
  }
  function queueVisibleRegions(type) {
    if (!state[type] || state.q || state.region || !map || !map.getBounds) return;
    var bounds = map.getBounds(), manifest = compactMeta[type];
    var next = Object.keys(manifest.regions).find(function(region) {
      if (regionLoads[type + "/" + region]) return false;
      var anchor = REGION_ANCHORS.find(function(v) { return region === v[0] || region.indexOf(v[0]) >= 0; });
      if (!anchor) anchor = region === "Luzon" ? [region,121,16] : region === "Visayas" ? [region,123,11] : region === "Mindanao" ? [region,125,8] : null;
      return anchor && bounds.contains([anchor[1],anchor[2]]);
    });
    if (next) idleJob("region-visible-" + type,function() { if (state[type] && !state.q && !state.region) loadNeededRegions(type,null,[next]).catch(function() { showStatus(); }); });
  }
  function refreshRegions() { NHFR_TYPES.forEach(function(type) { if (state[type]) loadNeededRegions(type).catch(function() { showStatus(); }); }); }
  var nationalPromise = null;
  function loadNational() {
    if (nationalPromise) return nationalPromise;
    var root = "/kidney-care/data/financial-assistance/";
    nationalPromise = fetchJSON(root + "manifest.json").then(function(manifest) {
      return Promise.all(manifest.shards.map(function(shard) { return fetchJSON(root + shard.file); })).then(function(shards) {
        Object.keys(manifest.badges || {}).forEach(function(id) {
          var badge = manifest.badges[id], hospital = BYID[id] || EVERY.find(function(c) { return c.id === id || (c._zRecord && c._zRecord.id === id); });
          if (!hospital) return;
          var record = normalizeOptional({id:badge.id,n:badge.name,a:badge.address,c:hospital.m,p:hospital.p,r:hospital.r,subtype:"malasakit",source_url:badge.source,service_url:badge.url,service_confirmed:true,phone:badge.phone || null},"assist-local");
          record._meta = {source_name:"Official assistance directory",source_url:badge.source,published:null,extracted:manifest.snapshot,coverage:manifest.coverage};
          markMalasakit(hospital, record); BYID[record.id] = record;
        });
        var seen = new Set();
        shards.forEach(function(collection) { collection.features.forEach(function(feature) {
          var p = feature.properties; if (seen.has(p.id)) return; seen.add(p.id);
          var hospital = p.type === "malasakit" && EVERY.find(function(c) { return fold(c.n) === fold(p.name) || c.id === p.match; });
          if (hospital) { markMalasakit(hospital); return; }
          var precise = /building|grounds|rooftop|verified/i.test(p.precision || "") && !/approximate|unverified/i.test(p.precision || "");
          var c = normalizeOptional({id:p.id,n:p.name,a:p.address,c:p.city || null,p:p.province || null,r:p.region || null,
            x:feature.geometry.coordinates[0],y:feature.geometry.coordinates[1],pr:precise ? "p" : null,subtype:p.type,
            service_url:p.url || p.source,service_confirmed:true,phone:p.phone || null},"assist-local");
          c._meta = {source_name:"Official assistance directory",source_url:p.source,published:null,extracted:manifest.snapshot,coverage:manifest.coverage};
          EVERY.push(c); BYID[c.id] = c;
        }); }); refreshSelects(); update({keepMap:true,chunked:true});
      });
    }).catch(function() { toast("National assistance directory unavailable. Local coverage may still be shown."); });
    return nationalPromise;
  }
  function loadIndexes() {
    ["hd","pd","kt"].forEach(function(t) { if (state[t]) loadType(t); });
    return Promise.all(allowedTypes().filter(function(t) { return state[t] && !/^(hd|pd|kt)$/.test(t); }).map(function(t) {
      if (indexLoads[t]) return indexLoads[t];
      var conf = (CFG.optional || {})[t] || {};
      return indexLoads[t] = Promise.all([fetchJSON(conf.index || "/kidney-care/data/" + t + "/" + t + "-index.json"), conf.addresses ? fetchJSON(conf.addresses).catch(function() { return []; }) : Promise.resolve([])]).then(function(payload) {
        var data = payload[0], addresses = new Map(payload[1]);
        fullRecords(data).forEach(function(row) { if (Array.isArray(row)) searchAddresses[row[0]] = row[6] || addresses.get(row[0]) || ""; });
        searchIndexes[t] = (fullRecords(data).length ? fullRecords(data) : data.index || data.rows || []).map(function(row) { return Array.isArray(row) ? row.concat(addresses.get(row[0]) || "") : row; });
        if (t === "assist-local" && conf.nationalIndex) return fetchJSON(conf.nationalIndex).then(function(rows) { searchIndexes[t] = searchIndexes[t].concat(rows); });
      }).catch(function() { delete indexLoads[t]; searchIndexes[t] = []; });
    })).then(function() { if (typeof document === "undefined" || !document) return; refreshRegions(); Object.keys(searchIndexes).forEach(function(type) { searchIndexes[type].forEach(function(row) { indexGeography(Array.isArray(row) ? {c:row[2],p:row[4],r:row[5]} : row); }); }); update({keepMap:true,chunked:true}); });
  }
  function hiddenMatches() {
    if (!state.q && !state.nearMode) return {count:0,types:[]};
    // Register every lazy row before deciding whether this query names a place.
    Object.keys(searchIndexes).forEach(function(type) {
      searchIndexes[type].forEach(function(row) { indexGeography(Array.isArray(row) ? {c:row[2],p:row[4],r:row[5]} : row); });
    });
    var tokens = queryTokens(), ids = new Set(), types = new Set();
    EVERY.forEach(function(c) {
      var hidden = services(c).filter(function(t) { return !state[t] && allowedTypes().indexOf(t) >= 0; });
      if (!(state.hd && isHdInquiry(c)) && hidden.length && matches(c,tokens,true) && (!state.nearMode || located(c) && km(state.here,c) <= NEAR_KM)) {
        ids.add(c.ukey || c.id); hidden.forEach(function(t) { types.add(t); });
      }
    });
    var nearCities = new Set();
    if (state.nearMode && state.here) EVERY.forEach(function(c) { if (located(c) && km(state.here,c) <= NEAR_KM) nearCities.add(fold(c.m)); });
    if (state.q || state.nearMode) Object.keys(searchIndexes).forEach(function(t) {
      if (state[t]) return;
      searchIndexes[t].forEach(function(row) {
        var id = Array.isArray(row) ? row[0] : row.id;
        if (BYID[id]) return;
        if (state.nearMode && !state.q) {
          var city = Array.isArray(row) ? row[2] : row.c;
          var nearby = nearCities.has(fold(city));
          if (!nearby) return;
        }
        var text = expand(geographicNames.has(tokens.join(" ")) ? (Array.isArray(row) ? [row[2],row[4],row[5],expand(row[8], true) === tokens.join(" ") ? row[8] : "",row[9]].join(" ") : [row.c,row.p,row.r].join(" ")) : (Array.isArray(row) ? row.slice(1).join(" ") : [row.n,row.a,row.c].join(" ")));
        if (tokens.every(function(token) { return (" " + text).indexOf(" " + token) >= 0; })) { ids.add(id); types.add(t); }
      });
    });
    return {count:ids.size,types:Array.from(types)};
  }
  function showStatus() {
    document.querySelectorAll("#lc-show button[data-type]").forEach(function(button) {
      button.setAttribute("aria-pressed", String(!!state[button.dataset.type]));
    });
    document.querySelectorAll("[data-only]").forEach(function(button) {
      button.setAttribute("aria-pressed", String(!!state[button.dataset.only] && allowedTypes().filter(function(t) { return state[t]; }).length === 1));
    });
    document.querySelectorAll("[data-journey]").forEach(function(button) {
      var types = JOURNEYS[button.dataset.journey];
      button.setAttribute("aria-pressed", String(allowedTypes().every(function(t) { return !!state[t] === (types.indexOf(t) >= 0); })));
    });
    idleJob("status", paintStatus);
  }
  function chipInScope(c, tokens, bounds) {
    return located(c) ? !bounds || bounds.contains([c.x,c.y]) : !!(tokens.length || state.region);
  }
  function paintStatus() {
    if (mapMoving) { statusDirty = true; return; }
    if (!$("lc-show")) return;
    var tokens = queryTokens();
    var bounds = !hasNamedSearch() && map && mapReady ? map.getBounds() : null;
    var visibleCounts = {}, resultCounts = {}, countedCards = new Set();
    var version = ++statusVersion;
    chunkRows(EVERY, function(c) {
      if (!matches(c,tokens,true) || state.nearMode && state.here && (!located(c) || km(state.here,c) > NEAR_KM) || !chipInScope(c, tokens, bounds)) return;
      if (countedCards.has(c.id)) return;
      countedCards.add(c.id);
      services(c).forEach(function(t) { visibleCounts[t] = (visibleCounts[t] || 0) + 1; });
    }, function() {
    state.results.forEach(function(c) { services(c).forEach(function(t) { resultCounts[t] = (resultCounts[t] || 0) + ((c.record_ids || {})[t] || [c.id]).length; }); });
    allowedTypes().forEach(function(t) {
      var button = document.querySelector('#lc-show button[data-type="' + t + '"]');
      if (!button) return;
      var count = visibleCounts[t] || 0;
      var unloaded = !typeMeta[t];
      var meta = typeMeta[t];
      var published = nhfrCounts[t] || (CFG.buildCounts || {})[t === "assist-local" ? "assistance" : t];
      button.setAttribute("aria-pressed",String(!!state[t]));
      if (!button.querySelector(".lc-show-count")) button.innerHTML = markerSvg(t) + '<span class="lc-show-label">' + esc(TYPE_NAMES[t]) + '</span><span class="lc-show-count"></span>';
      var countNode = button.querySelector(".lc-show-count");
      var busy = !!(typeLoads[t] && !meta && !typeErrors[t]);
      var text = typeErrors[t] ? "Retry" : busy ? "Loading…" : unloaded ? num(typeof published === "object" ? published.records : published || 0) + " national" : num(count);
      countNode.dataset.scope = unloaded ? "national" : tokens.length ? "search" : hasNamedSearch() ? "area" : "view";
      countNode.dataset.testid = "locator-type-count-" + t;
      button.setAttribute("aria-busy",String(busy)); button.title = typeErrors[t] || (busy ? "Loading service listings" : unloaded ? "National source total; activate this type for counts in this view" : hasNamedSearch() ? "Matching places beyond the map view, within your selected filters" : "Counts in this view");
      if (countNode.textContent !== text) countNode.textContent = text;
    });
    var hint = hiddenMatches(), slot = $("lc-hidden-matches"); slot.hidden = !hint.count;
    slot.replaceChildren();
    if (hint.count) { var button = document.createElement("button"); button.className = "lc-linkbtn"; button.type = "button"; button.textContent = hint.count + " more matches in " + hint.types.map(function(t) { return TYPE_NAMES[t]; }).join(" and ") + ". Show them."; button.onclick = function() { setTypes(hint.types,false); }; slot.appendChild(button); }
    if (!allowedTypes().some(function(t) { return state[t]; })) {
      el.msg.hidden = false; el.msg.innerHTML = '<p>Choose at least one type to see results</p><button type="button" class="lc-btn" id="lc-restore">Restore default</button>';
      $("lc-restore").onclick = function() { setTypes(["hd","pd","kt"],true); };
    } else if (!state.results.length && hint.count) { el.msg.hidden = true; }
    $("lc-coverage").hidden = !state["assist-local"];
    $("lc-coverage").textContent = "Financial assistance coverage: pilot NCR, Pampanga and Bulacan; partial published coverage. Call ahead.";
    if (state["assist-local"]) {
      var lookupButton = document.createElement("button"); lookupButton.type = "button"; lookupButton.className = "lc-linkbtn";
      lookupButton.textContent = "Choose your city or municipality"; lookupButton.id = "lc-home-open"; lookupButton.onclick = openHomeLookup;
      $("lc-coverage").appendChild(lookupButton);
    }
    $("lc-assistance-options").hidden = !state["assist-local"];
    var hasHD = !!state.hd;
    el.year.disabled = !hasHD;
    var hasOwnership = EVERY.some(function(c) { return services(c).some(function(t) { return state[t]; }) && c.g; });
    el.sector.disabled = !hasOwnership;
    $("lc-filter-note").textContent = (!hasHD ? "Accreditation year applies to hemodialysis clinics only. " : "") + (!hasOwnership ? "Ownership is not published for the selected types." : "");
    $("lc-key-content").innerHTML = allowedTypes().filter(function(t) { return state[t]; }).map(function(t) {
      return t === "hd" ? '<span>' + markerSvg("hd") + 'HD private</span><span>' + markerSvg("hd-public") + 'HD government</span>' : t === "assist-local" ? Object.keys(FA_NAMES).filter(function(k) { return faSub[k]; }).map(function(k) { return '<span>' + markerSvg(k) + esc(FA_NAMES[k]) + '</span>'; }).join("") : '<span>' + markerSvg(t) + esc(TYPE_NAMES[t]) + '</span>';
    }).join("") + (state.hd ? '<span>' + markerSvg("hospitals") + 'Level 3 hospital: ask about HD</span>' : "") + '<span>Precision labels identify approximate locations</span><span>Numbered circle: several facilities</span>';

    }, function() { return version === statusVersion && !mapMoving; });
  }
  function afterInput(fn, key) { requestAnimationFrame(function() { idleJob(key || "input-" + (++chunkSerial), fn); }); }
  // Yield between bounded pieces, including when an idle callback has timed out.
  function chunkRows(rows, visit, done, valid, limit) {
    var i = 0;
    function step() {
      if (valid && !valid()) return;
      var start = performance.now(), processed = 0;
      do { if (i >= rows.length) { done(); return; } visit(rows[i++]); }
      while (++processed < (limit || Infinity) && performance.now() - start < 6);
      idleJob("chunk-" + (++chunkSerial), step);
    }
    step();
  }
  var chunkSerial = 0, updateVersion = 0, statusVersion = 0;
  function initShow() {
    // UI glyphs follow shade changes even before the map library activates.
    new MutationObserver(function() {
      document.querySelectorAll('#lc-app .lc-marker-icon[data-marker-type]').forEach(function(icon) { icon.outerHTML = markerSvg(icon.getAttribute('data-marker-type')); });
      cardTemplates.clear(); EVERY.forEach(function(c) { delete c._rowKey; });
    }).observe(document.documentElement, {attributes:true,attributeFilter:["data-shade"]});
    readShow();
    document.querySelectorAll("[data-only]").forEach(function(button) { button.onclick = function() { setTypes([button.dataset.only], true); }; });
    var root = $("lc-show"); root.replaceChildren();
    root.addEventListener("pointerdown", function(e) { var chip = e.target.closest("button"); if (chip) chip.classList.add("lc-pressing"); }, {passive:true});
    ["pointerup","pointercancel","pointerleave"].forEach(function(type) { root.addEventListener(type, function() { root.querySelectorAll(".lc-pressing").forEach(function(chip) { chip.classList.remove("lc-pressing"); }); }, {passive:true}); });
    function serviceChoice(t) {
      var wrap = document.createElement("div"), chip = document.createElement("button");
      chip.type = "button"; chip.className = "lc-chip"; chip.dataset.type = t;
      chip.innerHTML = markerSvg(t) + '<span class="lc-show-label">' + esc(TYPE_NAMES[t]) + '</span><span class="lc-show-count"></span>';
      chip.onclick = function() {
        var retry = !!(typeErrors[t] && state[t]);
        if (!retry) state[t] = !state[t];
        chip.setAttribute("aria-pressed", String(state[t]));
        (function() {
          if (retry) { delete typeErrors[t]; loadNeededRegions(t).catch(function() { showStatus(); }); }
          if (state[t]) { loadType(t); if (state.q) loadIndexes(); }
          idleJob("show-url", writeShow);
          update({chunked:true,interactive:true});
        })();
      };
      wrap.className = "lc-show-choice"; wrap.append(chip); return wrap;
    }
    allowedTypes().forEach(function(t) { root.appendChild(serviceChoice(t)); });
    $("lc-apply").onclick = function() { window.dispatchEvent(new CustomEvent("lc:close-drawers")); };
    Object.keys(FA_NAMES).forEach(function(k) {
      var row = document.createElement("div"), label = document.createElement("label"), check = document.createElement("input");
      check.type = "checkbox"; check.checked = true; check.dataset.subtype = k; check.onchange = function() { faSub[k] = check.checked; update(); };
      label.appendChild(check); label.insertAdjacentHTML("beforeend", markerSvg(k)); label.appendChild(document.createTextNode(FA_NAMES[k]));
      row.className = "lc-fa-choice"; row.append(label); $("lc-assistance-options").appendChild(row);
    });
    var active = allowedTypes().filter(function(t) { return state[t]; });
    if (countsBoot) {
      // Current kidney payloads are nationwide. Paint the smallest active layer
      // first; the remaining default layers must not compete with that view.
      var first = ["pd","kt","hd"].find(function(t) { return state[t]; });
      active.filter(function(t) { return !/^(hd|pd|kt)$/.test(t); }).forEach(function(t) { loadType(t); });
      if (first) Promise.resolve(loadType(first)).then(function() {
        requestAnimationFrame(function() { idleJob("kidney-rest", function() {
          active.forEach(function(t) { if (state[t]) loadType(t); });
        }); });
      });
    } else active.forEach(function(t) { loadType(t); });
    window.addEventListener("popstate", restoreShowHistory);
  }
  var homeFocus = null;
  function openHomeLookup() {
    homeFocus = document.activeElement;
    window.dispatchEvent(new CustomEvent("lc:search"));
    if (!el.lookup || !el.lookup.isConnected || !el.lookup.dataset.lookup) { var lookup = document.createElement("div"); lookup.className = "lc-home-lookup"; if (state.selected) el.card.appendChild(lookup); else el.panel.prepend(lookup); el.lookup = lookup; }
    var cities = homeLookup.length ? homeLookup.map(function(row) { return row.lgu; }) : uniq(EVERY.filter(function(c) { return c._type === "assist-local"; }),"m");
    el.lookup.innerHTML = '<div class="lc-cardtop"><button class="lc-back" type="button" data-act="lookup-close">✕ Close details</button></div><h2 id="lc-home-title" class="lc-cn" tabindex="-1">Find assistance for your home city</h2><label for="lc-home-city">Choose your city or municipality</label><select id="lc-home-city" class="lc-sel"><option value="">Choose your city or municipality</option>' + cities.map(function(city) { return '<option>' + esc(city) + '</option>'; }).join("") + '</select><div id="lc-home-results"></div><p>Coverage: pilot NCR, Pampanga and Bulacan. Partial office listing; eligibility remains subject to office assessment.</p><p>Assistance programs may pause during election periods. Call ahead.</p>';
    el.lookup.hidden = false; el.lookup.dataset.lookup = "true"; $("lc-home-city").focus();
    if (!state.selected) { var url = new URL(location.href); history.pushState({lcLookup:true},"",url.pathname + url.search); }
  }
  function closeHomeLookup() { if (!el.lookup || !el.lookup.dataset.lookup) return; delete el.lookup.dataset.lookup; el.lookup.hidden = true; el.lookup.innerHTML = ""; if (homeFocus && homeFocus.isConnected) homeFocus.focus({preventScroll:true}); }
  app.addEventListener("click",function(e) {
    var link = e.target.closest("a[data-open-card]"), target = link && BYID[link.dataset.openCard];
    if (!link || !target || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault(); openCard(target.id);
  });
  app.addEventListener("click",function(e) { if (e.target.closest('[data-act="lookup-close"]')) { closeHomeLookup(); if (history.state && history.state.lcLookup) history.back(); } });
  window.addEventListener("popstate",closeHomeLookup);
  document.addEventListener("keydown",function(e) { if (e.key === "Escape" && !state.selected && el.lookup && el.lookup.dataset.lookup) { closeHomeLookup(); if (history.state && history.state.lcLookup) history.back(); } });
  function safeLink(url,label) { if (Array.isArray(url)) return url.map(function(value) { return safeLink(value,label); }).join(' · '); return /^https?:\/\//i.test(url || "") ? '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(label) + '</a>' : esc(label); }
  var JOURNEYS = {dialysis:["hd","pd"],travel:["hd"],primary:["yakap","gamot","tbdots"],financial:["assist-local"],transplant:["kt","laboratories","blood"]};
  function initJourneys() {
    var financial = $("lc-qs-financial"); if (!faEnabled && financial) financial.remove();
    document.querySelectorAll("[data-journey]").forEach(function(button) {
      button.onclick = function() {
        var journey = button.dataset.journey;
        if (window.lcNeeds) window.lcNeeds.close(false);
        if (journey !== "financial") closeHomeLookup();
        setTypes(JOURNEYS[journey], true);
        ensureCard().catch(function() { /* Immediate actions remain available. */ });
        writeShowNow(); openList();
        el.q.placeholder = journey === "travel" ? "Destination city, street or landmark" : "Search a street, landmark, city or clinic";
        el.q.setAttribute("aria-label", el.q.placeholder);
        if (journey === "financial") { openHomeLookup(); Promise.resolve(loadType("assist-local")).then(function() { if (el.lookup && el.lookup.dataset.lookup) { var select = $("lc-home-city"); if (select && !select.value) select.innerHTML = '<option value="">Choose your city or municipality</option>' + homeLookup.map(function(row) { return '<option>' + esc(row.lgu) + '</option>'; }).join(""); } }); }
        else (journey === "dialysis" ? el.near : el.q).focus();
      };
    });
    var menu = $("lc-journey-menu");
    if (!faEnabled && menu) menu.querySelector('option[value="financial"]').remove();
    if (menu) menu.onchange = function() { var button = $("lc-qs-" + menu.value); if (button) button.click(); menu.value = ""; };
    var group = document.querySelector(".lc-quick"), queued = window.lcQueuedJourney;
    if (window.lcQuickStart) group.removeEventListener("click", window.lcQuickStart, true);
    delete window.lcQuickStart; delete window.lcQueuedJourney;
    group.querySelectorAll("[aria-busy]").forEach(function(button) { button.removeAttribute("aria-busy"); });
    var pending = queued && group.querySelector('[data-journey="' + queued + '"]');
    if (pending) pending.click();
  }
  function cardNextSteps() { return cardModule.cardNextSteps.apply(null, arguments); }
  function shareCenter() { return cardModule.shareCenter.apply(null, arguments); }
  // Reuse the existing storage key and migrate Primary/Backup selections by ID.
  var savedCenters = (function() {
    var out = Object.create(null);
    try {
      var value = JSON.parse(localStorage.getItem("rcm-locator-centers"));
      if (value && typeof value === "object" && !Array.isArray(value)) Object.keys(value).forEach(function(key) {
        var c = value[key];
        if (c && typeof c.id === "string" && /^[a-zA-Z0-9_-]+$/.test(c.id) && typeof c.n === "string") {
          var kept = out[c.id] || {};
          ["id","n","types","precision","phone","directions"].forEach(function(field) { var v = c[field]; if (v !== null && v !== undefined && v !== "" && (!Array.isArray(v) || v.length)) kept[field] = v; });
          out[c.id] = kept;
        }
      });
      if (Object.keys(out).length) localStorage.setItem("rcm-locator-centers",JSON.stringify(out));
    } catch (e) {}
    return out;
  })();
  function favoriteButton(c) {
    var saved = !!savedCenters[c.id], label = (saved ? "Remove " : "Add ") + displayName(c) + (saved ? " from favorites" : " to favorites");
    return '<button type="button" class="lc-btn lc-favorite" data-act="favorite" data-favorite-id="' + esc(c.id) + '" data-center="' + esc(c.id) + '" aria-pressed="' + saved + '" aria-label="' + esc(label) + '" title="' + esc(label) + '"><span aria-hidden="true">' + (saved ? '★' : '☆') + '</span></button>';
  }
  function persistFavorites(message) {
    try { localStorage.setItem("rcm-locator-centers",JSON.stringify(savedCenters)); toast(message); }
    catch (e) { toast("Saved for this visit. Device storage is unavailable."); }
    if (cardTemplates) cardTemplates.clear();
    paintSaved();
  }
  function saveCenter(role,c) {
    savedCenters[c.id] = {id:c.id,n:displayName(c),types:services(c),precision:located(c) ? isPrecise(c) ? "Precisely located." : "Approximate location. Confirm the address before traveling." : "Location: Not published.",phone:cardModule ? (contacts(c).phones[0] || [])[1] || null : immediatePhone(c) || null,directions:cardModule ? dirLinks(c)[0][1] : "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(buildingPin(c) ? c.y + "," + c.x : displayName(c) + ", " + directionsAddress(c))};
    persistFavorites("Added to favorites");
  }
  function removeFavorite(id) {
    var fromSaved = document.activeElement && document.activeElement.dataset.act === "remove-favorite";
    delete savedCenters[id]; persistFavorites("Removed from favorites");
    if (fromSaved) { var next = $("lc-saved").querySelector('[data-act="remove-favorite"]') || $("lc-favorites-toggle"); if (next) next.focus({preventScroll:true}); }
  }
  function toggleFavorite(c) { if (savedCenters[c.id]) removeFavorite(c.id); else saveCenter(null,c); }
  function paintSaved() {
    var slot = $("lc-saved"), toggle = $("lc-favorites-toggle"); if (!slot) return;
    var ids = Object.keys(savedCenters);
    if (toggle) { toggle.querySelector("span").textContent = "Favorites (" + ids.length + ")"; toggle.setAttribute("aria-label","Favorites, " + ids.length + " saved centers"); }
    slot.innerHTML = ids.map(function(id) {
      var c = savedCenters[id], url = location.origin + location.pathname + "?c=" + encodeURIComponent(id) + (Array.isArray(c.types) ? "&show=" + encodeURIComponent(c.types.filter(function(t) { return allowedTypes().indexOf(t) >= 0; }).join(",")) : "");
      return '<li><a class="lc-favorite-name" href="' + esc(url) + '">' + esc(c.n) + '</a><button type="button" class="lc-btn lc-favorite-remove" data-act="remove-favorite" data-id="' + esc(id) + '" aria-label="Remove ' + esc(c.n) + ' from favorites">Remove</button><p class="lc-small">' + esc(c.precision || 'Location precision: Not published.') + '</p><div class="lc-acts">' + (/^\+63\d{9,10}$/.test(c.phone || '') ? '<a class="lc-act lc-call" href="tel:' + esc(c.phone) + '">Call</a>' : '') + (/^https:\/\//.test(c.directions || "") ? '<a class="lc-dir lc-directions" href="' + esc(c.directions) + '" target="_blank" rel="noopener">Directions</a>' : '') + '</div></li>';
    }).join("") || '<li>No favorites yet. Tap a center’s star to save it.</li>';
    document.querySelectorAll("[data-favorite-id]").forEach(function(button) {
      var id = button.dataset.favoriteId, saved = !!savedCenters[id], name = saved ? savedCenters[id].n : button.getAttribute("aria-label").replace(/^Remove /, "").replace(/ from favorites$/, "").replace(/^Add /, "").replace(/ to favorites$/, "");
      var label = (saved ? "Remove " : "Add ") + name + (saved ? " from favorites" : " to favorites");
      button.setAttribute("aria-pressed",String(saved)); button.setAttribute("aria-label",label); button.title = label; button.querySelector("span").textContent = saved ? "★" : "☆";
    });
  }
  var listMemory = null;
  function rememberList() {
    listMemory = {scrollTop:listScroll.scrollTop,q:state.q,region:state.region,prov:state.prov,muni:state.muni,sector:state.sector,year:state.year,prec:state.prec,training:state.training,show:allowedTypes().filter(function(t) { return state[t]; })};
    history.replaceState(Object.assign({},history.state,{lcList:listMemory}),"",location.href);
  }
  function restoreList() {
    if (listMemory) { listScroll.scrollTop = listMemory.scrollTop; renderWindow(true); }
  }
  var PROGRAM_URLS = {yakap:"https://www.philhealth.gov.ph/yakap/",gamot:"https://www.philhealth.gov.ph/circulars/2025/PC2025-0013.pdf",tbdots:"https://www.philhealth.gov.ph/benefits/",abtc:"https://www.philhealth.gov.ph/benefits/",hiv:"https://www.philhealth.gov.ph/benefits/",asc:"https://www.philhealth.gov.ph/benefits/",cancer:"https://www.philhealth.gov.ph/benefits/","assist-local":"https://aics.dswd.gov.ph/services/",hd:"https://www.philhealth.gov.ph/benefits/",pd:"https://www.philhealth.gov.ph/benefits/",kt:"https://www.philhealth.gov.ph/benefits/"};
  function publicContacts() { return cardModule.publicContacts.apply(null, arguments); }
  // Calendar-only parsing avoids locale ambiguity and daylight-saving boundary errors.
  function listedDate() { return cardModule.listedDate.apply(null, arguments); }
  function listedStatus() { return cardModule.listedStatus.apply(null, arguments); }

  function confirmationChip() { return cardModule.confirmationChip.apply(null, arguments); }
  function closeConfirmation(chip, restore) {
    chip.querySelector('.lc-confirm-popover').hidden = true;
    var toggle = chip.querySelector('.lc-confirm-toggle'); toggle.setAttribute('aria-expanded','false');
    if (restore) toggle.focus();
  }
  document.addEventListener('click',function(e) {
    var toggle = e.target.closest('.lc-confirm-toggle'), close = e.target.closest('.lc-confirm-close');
    document.querySelectorAll('.lc-confirm-toggle[aria-expanded="true"]').forEach(function(button) {
      if (button !== toggle && !button.closest('.lc-confirm-chip').contains(e.target)) closeConfirmation(button.closest('.lc-confirm-chip'),false);
    });
    if (close) closeConfirmation(close.closest('.lc-confirm-chip'),true);
    if (toggle) { var pop = toggle.closest('.lc-confirm-chip').querySelector('.lc-confirm-popover'); pop.hidden = !pop.hidden; toggle.setAttribute('aria-expanded',String(!pop.hidden)); }
  });
  document.addEventListener('keydown',function(e) {
    if (e.key !== 'Escape' || document.querySelector("#vid-lb.open,#rc-appearance:not([hidden])")) return;
    var toggle = document.querySelector('.lc-confirm-toggle[aria-expanded="true"]');
    if (toggle) { closeConfirmation(toggle.closest('.lc-confirm-chip'),true); e.preventDefault(); e.stopImmediatePropagation(); }
  },true);
  document.addEventListener('focusin',function(e) {
    document.querySelectorAll('.lc-confirm-toggle[aria-expanded="true"]').forEach(function(button) { if (!button.closest('.lc-confirm-chip').contains(e.target)) closeConfirmation(button.closest('.lc-confirm-chip'),false); });
  });
  function licenseHtml() { return cardModule.licenseHtml.apply(null, arguments); }
  function optionalCard(c) { return cardModule ? cardModule.optionalCard(c) : immediateCard(c); }
  function sectionHtml() { return cardModule.sectionHtml.apply(null, arguments); }
  function facilityType() { return cardModule.facilityType.apply(null, arguments); }
  function editorialHeader() { return cardModule.editorialHeader.apply(null, arguments); }
  function editorialCard() { return cardModule.editorialCard.apply(null, arguments); }
  app.addEventListener("change",function(e) {
    if (e.target.id !== "lc-home-city" && e.target.id !== "expanded-lc-home-city") return;
    var city = e.target.value, home = homeLookup.find(function(row) { return row.lgu === city; }); (e.target.closest(".lc-expanded-dialog") || app).querySelector("[id$=lc-home-results]").innerHTML = EVERY.filter(function(c) { return c._type === "assist-local" && (home ? home.offices.indexOf(c.id) >= 0 : fold(c.m) === fold(city)); }).map(function(c) { return '<p><button class="lc-linkbtn" type="button" data-act="twin" data-id="' + esc(c.id) + '">' + esc(displayName(c)) + '</button></p>' + optionalCard(c).replace(/<label for="lc-home-city">[\s\S]*?<div id="lc-home-results"><\/div>/, '').replace(/<div class="lc-cardtop">.*?<\/div>/, ''); }).join("") || "No office verified in this extract. This does not mean assistance is unavailable.";
  });

  // ── helpers ────────────────────────────────────────────────────────────────────────────────────────────────
  function todayIso() {
    var m = /[?&]asof=(\d{4}-\d\d-\d\d)/.exec(location.search);    // preview the wording on a later date
    if (m) return m[1];
    var d = new Date();
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  // Parse calendar components in UTC; never shift a published date to local time.
  function formatDate(value) {
    return String(value == null ? "" : value).replace(/\b(\d{4})-(\d{2})-(\d{2})(?:T[0-9:.+Z-]+)?\b/g, function(raw,y,m,d) {
      var date = new Date(Date.UTC(+y,+m-1,+d));
      return date.getUTCFullYear() === +y && date.getUTCMonth() === +m-1 && date.getUTCDate() === +d ? MONTHS[+m-1] + " " + (+d) + ", " + y : "Date unavailable";
    });
  }
  var fmtDate = formatDate;
  window.lcFormatDate = formatDate;
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fold(s) {
    return String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
      .replace(/[^a-z0-9]+/g, " ").trim();
  }
  var acronyms = new Set("JRRMMC PGH NKTI DOH LGU RHU PHIC HD PD CKD ESRD BF I II III IV V VI VII VIII IX X OPC FMC BBR PCI RCI BDC DCI DMC SJDM UST UP CPU SPH YAKAP GAMOT NCR BARMM ARMM CHO MHO BHS BHC TB PHO PNP DSWD PCSO MSWDO CSWDO".split(" "));
  function displayName(c) {
    if (c._name) return c._name;
    var name = String(c.display_name || c.n || "").replace(/&amp;/gi, "&").replace(/\s*\/\s*/g, " / ");
    var first = true;
    return name.replace(/\p{L}+(?:['’]\p{L}+)?\.?/gu, function (token) {
      var word = token.replace(/\.$/, ""), upper = word.toUpperCase(), lower = word.toLowerCase();
      var suffix = {inc:"Inc.",corp:"Corp.",co:"Co.",st:"St.",sto:"Sto.",sta:"Sta.",ma:"Ma.",dr:"Dr.",jr:"Jr.",sr:"Sr."};
      var out = suffix[lower] || (!first && /^(of|the|and|de|del|ng|sa|at)$/.test(lower) ? lower :
        acronyms.has(upper) || (/^[A-Z]{2,6}$/.test(upper) && !/[AEIOU]/.test(upper)) ? upper :
        lower[0].toUpperCase() + lower.slice(1));
      if (!suffix[lower] && /\.$/.test(token)) out += ".";
      first = false; return out;
    });
  }
  var numberFormat = new Intl.NumberFormat("en-US");
  function num(n) { return numberFormat.format(n); }
  function km(a, b) {
    var R = 6371, toR = Math.PI / 180;
    var dLat = (b.y - a.y) * toR, dLon = (b.x - a.x) * toR;
    var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(a.y * toR) * Math.cos(b.y * toR) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R * Math.asin(Math.sqrt(s));
  }
  function fmtKm(d) { return d < 10 ? d.toFixed(1) + " km" : Math.round(d) + " km"; }
  function announce(t) { el.live.textContent = ""; setTimeout(function () { el.live.textContent = t; }, 40); }
  function toast(t) {
    el.toast.textContent = t; el.toast.classList.add("on");
    clearTimeout(toast.t); toast.t = setTimeout(function () { el.toast.classList.remove("on"); }, 2600);
  }
  function copy(text, done) {
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { if (!document.execCommand("copy")) throw new Error("Copy unavailable"); toast(done); } catch (e) { toast("Copy failed. Select the text and copy it."); }
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { toast(done); }, fallback);
    else fallback();
  }
  // Presentation only: source spelling, unit identifiers and coordinates stay intact.
  function formatAddress(value) {
    var text = String(value || "").replace(/\s+/g, " ").trim();
    var keep = new Set("NCR BARMM ARMM MIMAROPA CALABARZON SOCCSKSARGEN CAR PH HD PD CKD ESRD PHIC FDA HMO UST FEU CPU SPH FMC PNP DSWD PCSO MSWDO CSWDO PHO TB DOTS YAKAP GAMOT QC SJDM GMA CDO PO UP PGH NKTI DOH LGU RHU CHO MHO BGC CBD SM BF BPI PNB LRT MRT NLEX SLEX EDSA GF LGF UGF MC BDO DBP I II III IV V VI VII VIII IX X XI XII".split(" "));
    var abbreviations = {mcarthur:"McArthur",macarthur:"MacArthur",mckinley:"McKinley",brgy:"Brgy",bgy:"Bgy",bldg:"Bldg",ctr:"Ctr",cpd:"Cpd",pkwy:"Pkwy",mt:"Mt",blk:"Blk",lot:"Lot",rm:"Rm",flr:"Flr",rd:"Rd",st:"St",ave:"Ave",dr:"Dr",hwy:"Hwy",blvd:"Blvd",no:"No",jr:"Jr",sr:"Sr",sto:"Sto",sta:"Sta"};
    return text.replace(/[\p{L}\d]+(?:['’][\p{L}]+)?/gu, function(word, offset) {
      var upper = word.toUpperCase(), lower = word.toLowerCase();
      if (/^\d+(st|nd|rd|th)$/i.test(word)) return lower;
      if (/\d/.test(word) || word.length === 1 || keep.has(upper)) return upper;
      if (abbreviations[lower]) return abbreviations[lower];
      if (/^(de|del|dela|la|las|los|of|the|and|ng|sa|ni|y|cor)$/.test(lower) && text.slice(0,offset).trim() && !/[,;]\s*$/.test(text.slice(0,offset))) return lower;
      if (/^[A-Z]{2,5}$/.test(upper) && !/[AEIOUY]/.test(upper)) return upper;
      // Retain intentional internal capitals, e.g. McArthur and McKinley.
      if (/[a-zà-ÿ]/.test(word) && /[A-ZÀ-ß]/.test(word.slice(1))) return word;
      return lower.replace(/(^|['’])\p{L}/gu, function(letter) { return letter.toUpperCase(); });
    });
  }
  function address(c) {
    if (c.va) return formatAddress(c.va);
    var parts = [c.s, c.m];
    if (fold(c.p) !== fold(c.m) && fold(c.p) !== "city of " + fold(c.m)) parts.push(c.p);   // Marikina City, Marikina City
    return formatAddress(parts.filter(Boolean).join(", "));
  }
  function isPrecise(c) { return !!PRECISE[c.q] || ((/^(yakap|gamot|tbdots)$/.test(c._type)) && c.source_kind === "osm" && c.q === "street"); }

  // ── PhilHealth Z Benefits facilities ───────────────────────────────────────────────────────────────────────
  function hasKT(c) { return (c.zp || []).some(function (p) { return p.indexOf("kt") === 0; }); }
  function hasPD(c) { return (c.zp || []).indexOf("pd") >= 0; }
  function zPackages(c) { return (c.zp || []).map(function (p) { return ZPKG[p]; }).join("; "); }
  // the label says what PhilHealth's list says: its category (hospital or freestanding dialysis clinic) and its packages
  function zLabel(c) {
    return "PhilHealth Z Benefits contracted " + (c.h ? "hospital" : "dialysis clinic") + ": " + zPackages(c);
  }
  function zNote(c) {
    if (c.philhealth_accredited === false) return "DOH-licensed transplant facility; PhilHealth Z Benefits contract not listed. Ask about available services and coverage before traveling.";
    return hasKT(c)
      ? "Listed by PhilHealth as contracted for the Z Benefits package; ask for the hospital’s Z Benefits coordinator. DOH licensing and a PhilHealth Z Benefits contract are listed separately."
      : "Listed by PhilHealth as contracted for the Z Benefits package; ask for the " + (c.h ? "hospital" : "clinic") + "’s Z Benefits coordinator. Other peritoneal dialysis providers without a PhilHealth Z contract are not shown.";
  }
  function zSourceLine() {
    return "Source: PhilHealth Z Benefits contracted list as of " + fmtDate(ZMETA.as_of) + " · checked " + fmtDate(ZMETA.checked) + ".";
  }
  function noun(c) { return c.z ? (c.h ? "hospital" : "clinic") : "clinic"; }

  // accreditation wording (Dr. Rivero, Dec 2 2026: the neutral form, no "expired" badge)
  function suppliedRecord(c) { return [c].concat(c._optional || []).find(function(r) { return r.supplied_by; }); }
  function accText(c) {
    if (c.supplied_by) return "Accredited for hemodialysis, as reported to Renal Care Matters (" + fmtDate(c.supplied_date) + "). Hospital-based units are not in PhilHealth’s freestanding-clinic list; ask the unit about coverage";
    if (c.doh_2025) return "Dialysis listed in the DOH 2025 hospital licenses; confirm with the hospital before visiting. PhilHealth dialysis accreditation not listed";
    if (c.philhealth_accredited === false) return "PhilHealth accreditation not listed";
    if (c._type) return TYPE_NAMES[c._type];
    if (c.z) return zLabel(c);
    if (c.a < today) {
      return "PhilHealth-accredited; listed through " + fmtDate(c.a) + "; renewal not yet shown in PhilHealth’s latest list (" + fmtDate(META.as_of) + ")";
    }
    return "PhilHealth-accredited until " + fmtDate(c.a);
  }
  function overrideLocation(c) {
    if (!c.source_kind || !c.checked) return "";
    if (c.label && /^Location from /.test(c.label)) return c.label + ".";
    var label = c.source_kind === "nhfr" ? "the DOH Health Facility Registry" :
      c.source_kind === "osm" ? "OpenStreetMap" :
      c.source_kind === "center-confirmed" ? (c.label || "the center, confirmed by phone") : c.label;
    return "Location from " + label + " (checked " + fmtDate(c.checked) + ").";
  }
  function overrideLocationHtml(c) {
    var text = overrideLocation(c);
    return text ? '<p class="lc-location-source">' + esc(text) + '</p>' : "";
  }
  function precText(c) {
    if (!located(c)) return "Location not mapped";
    if (c.q === "barangay") return "Approximate: barangay center" + (c.barangay || c.m || c.c ? " (" + displayName({n:c.barangay || c.m || c.c}) + ")" : "") + ".";
    if (c.source_kind) return overrideLocation(c);
    var w = noun(c);
    switch (c.q) {
      case "facility": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + " itself." : "Location: mapped at the " + w + " itself.";
      case "building": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + "’s building." : "Location: mapped at the " + w + "’s building.";
      case "street": return "Approximate location: on the " + w + "’s street.";
      case "barangay": return "Approximate: barangay center" + (c.barangay || c.m || c.c ? " (" + displayName({n:c.barangay || c.m || c.c}) + ")" : "") + ".";
      case "city_center": return "Approximate location: city or town center" + (c.ps === "city hall" ? " (city or municipal hall)" : "") + ".";
      default: return "Approximate location: somewhere in the city or municipality, not the " + w + ".";
    }
  }
  function monthYear(iso) { var p = iso.split("-"); return MONTHS[+p[1] - 1] + " " + p[0]; }
  function sourceLine() {
    return "Source: PhilHealth accredited list as of " + fmtDate(META.as_of) + " · checked " + fmtDate(META.checked) + ".";
  }

  // directions: search by name and address; only facility, building or verified points also pass coordinates
  function dirLinks() { return cardModule.dirLinks.apply(null, arguments); }
  function buildingPin(c) { return located(c) && !!PRECISE[c.q]; }
  function directionsAddress(c) {
    var base = String(c.va || c._publishedAddress || [c.s, displayName({n:c.barangay})].filter(Boolean).join(", ")).replace(/[\s,;]+$/, "");
    if (c.barangay) base = base.replace(new RegExp(String(c.barangay).replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "gi"), displayName({n:c.barangay}));
    return formatAddress([c.m || c.c, c.p].reduce(function(acc, v) { return v && acc.toLowerCase().indexOf(String(v).toLowerCase()) < 0 ? acc + (acc ? ", " : "") + v : acc; }, base));
  }
  function phoneValue() { return cardModule.phoneValue.apply(null, arguments); }
  function phoneHtml() { return cardModule.phoneHtml.apply(null, arguments); }
  function approximateExplanation(c) {
    if (!located(c) || buildingPin(c)) return "";
    var text = c.q === 'barangay' ? "Shown at the center of Barangay " + displayName({n:c.barangay || c.m || c.c}) + ". Many places in the provinces don't have numbered street addresses, so the map can only show the barangay. Ask for a nearby landmark when you call, or use Directions to search for the facility by name." : c.q === 'street' ? "On " + (c.s || c._publishedAddress || directionsAddress(c)) + "; the exact building isn't marked." : "Shown at the center of " + (c.m || c.c || c.p) + "; the exact location isn't published yet. Call ahead or use Directions to search for the facility by name.";
    var id = "lc-approx-" + c.id;
    return '<button type="button" class="lc-linkbtn" data-act="approx-info" aria-label="About this approximate location" aria-expanded="false" aria-controls="' + esc(id) + '">ⓘ</button><p class="lc-approx-explanation" id="' + esc(id) + '" hidden>' + esc(text) + '</p>';
  }
  function contacts() { return cardModule.contacts.apply(null, arguments); }
  function actionIcon(kind) {
    var paths = {call:'M5 3h4l2 5-3 2c2 3 3 4 6 6l2-3 5 2v4c0 2-3 3-5 2C9 19 5 15 3 8 2 6 3 3 5 3Z',directions:'m12 2 10 10-10 10L2 12Zm-5 10h9m-3-3 3 3-3 3',email:'M3 5h18v14H3Zm0 0 9 8 9-8',share:'M12 16V2m-5 5 5-5 5 5M5 12H3v10h18V12h-2'};
    return '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="' + paths[kind] + '"/></svg>';
  }
  document.addEventListener("keydown", function(e) {
    if (e.key !== "Escape" || document.querySelector("#vid-lb.open,#rc-appearance:not([hidden])")) return;
    var chooser = document.querySelector(".lc-map-choice[open],.lc-more-numbers[open]");
    if (chooser) { chooser.open = false; chooser.querySelector("summary").focus(); e.preventDefault(); e.stopImmediatePropagation(); }
  }, true);
  var mapChoiceKey = "rcm-locator-maps";
  function directionsChooser() { return cardModule.directionsChooser.apply(null, arguments); }
  document.addEventListener("toggle", function(e) {
    if (!e.target.matches || !e.target.matches(".lc-map-choice") || !e.target.open) return;
    var last; try { last = localStorage.getItem(mapChoiceKey); } catch (error) {}
    e.target.querySelectorAll("[data-map-choice]").forEach(function(a) { a.classList.toggle("lc-map-preferred", a.dataset.mapChoice === last); a.setAttribute("aria-label", a.getAttribute("aria-label").replace(/ \(last used\)$/, "") + (a.dataset.mapChoice === last ? " (last used)" : "")); });
  }, true);
  document.addEventListener("click", function(e) {
    var a = e.target.closest("[data-map-choice]"); if (!a) return;
    try { localStorage.setItem(mapChoiceKey, a.dataset.mapChoice); } catch (error) {}
    a.closest("details").open = false;
  });

  function contactBlock() { return cardModule.contactBlock.apply(null, arguments); }

  function needsExactAddress(c) {
    return !(isPrecise(c) || (!/^(yakap|gamot|tbdots)$/.test(c._type) && (typeof c.x !== "number" || typeof c.y !== "number")));
  }
  function findDetailRecord(id) {
    for (var i = 0; i < EVERY.length; i++) {
      if (EVERY[i].id === id) return EVERY[i];
      var member = (EVERY[i]._optional || []).find(function(record) { return record.id === id; });
      if (member) return member;
    }
    return BYID[id];
  }
  // One ask at the bottom of the card: corrections, plus the exact address when the pin is approximate.
  function exactAddressRequest(c) {
    if (!needsExactAddress(c)) return "";
    return '<p class="lc-exact-request">Is this your ' + (c._type === "assist-local" ? 'office' : 'center') + '? Send a correction or your exact address, so patients can get directions and travel times.</p>';
  }
  function reportHref(c) {
    var body = [
      (c.z ? "Z Benefits facility: " : "Clinic: ") + displayName(c), "ID: " + c.id, "Link: " + SITE + "?c=" + c.id, "",
      "Details shown now:",
      "Address: " + address(c),
      "Phone: " + ((c.t || []).map(function (t) { return t[0]; }).join(" / ") || "none listed"),
      "Email: " + ((c.e || []).map(function (e) { return e[0]; }).join(" / ") || "none listed"),
      "PhilHealth: " + accText(c),
      "Map point: " + c.y + ", " + c.x + " (" + String(c.q || "unmapped").replace("_", " ") + ")", "",
      "What is wrong:", "", "What is correct, and how you know:", ""
    ];
    if (needsExactAddress(c)) body = body.concat([
      "If this is your " + (c._type === "assist-local" ? "office" : "center") + ", please also send:",
      "Full street address (building, floor or unit, street, barangay, city or municipality, province)",
      "A Google Maps link or plus code for the entrance", "The PhilHealth accreditation number",
      "Your name and role", "",
      "We confirm every update by calling your published number before it appears on the map."
    ]);
    body = body.join("\n");
    return "mailto:" + CFG.report + "?subject=" + encodeURIComponent((needsExactAddress(c) ? "Correction or exact address: " : "Wrong details: ") + c.n + " (" + c.id + ")") +
      "&body=" + encodeURIComponent(body);
  }

  // ── search ─────────────────────────────────────────────────────────────────────────────────────────────────
  // Shared by query tokens, loaded cards and unloaded regional indexes.
  // Keep branch words in the query so e.g. SLMC Quezon does not hide location.
  var ALIASES = [
    [/\bust\b/g, "university santo tomas"],
    [/\bslmc\b/g, "luke medical center"],
    [/\bmmc\b/g, "makati medical center"],
    [/\bnkti\b/g, "national kidney transplant institute"],
    [/\bpgh\b/g, "philippine general hospital"],
    [/\bpcmc\b/g, "philippine children medical center"],
    [/\bphc\b/g, "philippine heart center"],
    [/\beamc\b/g, "east avenue medical center"],
    [/\bvmmc\b/g, "veterans memorial medical center"],
    [/\bspmc\b/g, "southern philippines medical center"],
    [/\bbghmc\b/g, "baguio general hospital medical center"],
    [/\bjrrmmc\b/g, "jose reyes memorial medical center"],
    [/\bcghmc\b/g, "chinese general hospital medical center"],
    [/\bcsmc\b/g, "cardinal santos medical center"],
    [/\bqc\b/g, "quezon city"], [/\bmetro manila\b/g, "ncr"], [/\bbaliuag\b/g, "baliwag"], [/\bsta\b/g, "santa"],
    [/\bsto\b/g, "santo"], [/\bgensan\b/g, "general santos"], [/\bcdo\b/g, "cagayan de oro"], [/\bpob\b/g, "poblacion"],
    [/\bbrgy\b/g, "barangay"], [/\bstreet\b/g, "st"], [/\bavenue\b/g, "ave"]
  ];
  // Hospital abbreviations from William's list (Dec 7 2026). Listing text that holds the full name also carries the
  // abbreviation, so "tmc" finds both Tondo Medical Center and The Medical City. Query text is never tagged.
  var ABBR_TAGS = [
    ["armmc", "amang rodriguez memorial medical center"], ["lcp", "lung center of the philippines"],
    ["nch", "national children s hospital"], ["ncmh", "national center for mental health"],
    ["poc", "philippine orthopedic center"], ["qmmc", "quirino memorial medical center"],
    ["ritm", "research institute for tropical medicine"], ["rmc", "rizal medical center"], ["slh", "san lazaro hospital"],
    ["tmc", "tondo medical center", "the medical city"], ["ahmc", "asian hospital"], ["chh", "chong hua hospital"],
    ["dlsumc", "de la salle university medical center"], ["uerm uermmmci", "university of the east ramon magsaysay"],
    ["usth", "santo tomas hospital"], ["gc bgc", "luke s medical center global city"],
    ["bmc", "batangas medical center"], ["cvmc", "cagayan valley medical center"],
    ["itrmc", "ilocos training and regional medical center"], ["jblmgh", "jose b lingad memorial"],
    ["mmmhmc", "mariano marcos memorial hospital"], ["vsmmc", "vicente sotto memorial medical center"],
    ["wvmc", "western visayas medical center"], ["crmc", "cotabato regional"],
    ["nmmc", "northern mindanao medical center"], ["zcmc", "zamboanga city medical center"]
  ];
  function expand(s, raw) {
    s = " " + fold(s) + " ";
    ALIASES.forEach(function (a) { s = s.replace(a[0], a[1]); });
    s = s.replace(/\s+/g, " ");
    if (!raw && s.length > 12) {
      var tags = "";
      for (var i = 0; i < ABBR_TAGS.length; i++) for (var j = 1; j < ABBR_TAGS[i].length; j++) if (s.indexOf(" " + ABBR_TAGS[i][j] + " ") >= 0) { tags += " " + ABBR_TAGS[i][0]; break; }
      s += tags;
    }
    return s.trim();
  }
  function hay(c) {
    var h = expand([c.n, displayName(c), c.s, c.m, c.p, c.r, c.barangay, c.zip, (c.old_names || []).join(" ")].join(" "));
    if (c.doh_2025) h += " " + expand("hospital dialysis unit hospital based hemodialysis doh 2025 licensed hospital" + (c.doh_2025.level ? " " + c.doh_2025.level : ""));
    if (c.supplied_by) h += " " + expand("renal care unit hospital based dialysis unit " + (c.hep || []).map(function(v) { return "hepatitis " + v + " hep " + v + " hep" + v; }).join(" ") + (c.hep && c.hep.length ? " hepatitis positive hbsag hcv isolation" : ""));
    if (c.z) h += " " + expand("philhealth z benefits zbenefits " + c.lv + " " + zPackages(c) + (hasKT(c) ? " transplantation kt" : "") + (hasPD(c) ? " pd first capd" : ""));
    if (/baliwag/.test(h)) h += " baliuag";
    if (/ncr/.test(h)) h += " metro manila manila";
    if (/^santa | santa /.test(" " + h)) h += " sta";
    return " " + h + " ";
  }

  // ── filters ───────────────────────────────────────────────────────────────────────────────────────────────
  function options(sel, values, all) {
    var cur = sel.value;
    sel.innerHTML = '<option value="">' + esc(all) + "</option>" + values.map(function (v) {
      return '<option value="' + esc(v) + '">' + esc(v) + "</option>";
    }).join("");
    sel.value = values.indexOf(cur) >= 0 ? cur : "";
    sel.disabled = values.length === 0;
  }
  function uniq(list, key) {
    var seen = {}, out = [];
    list.forEach(function (c) { var v = c[key]; if (v && !seen[v]) { seen[v] = 1; out.push(v); } });
    return out;
  }
  function refreshSelects() {
    var labels = {};
    (META.regions || []).concat(uniq(EVERY,"r")).forEach(function(r) { var key = regionKey(r); if (!labels[key]) labels[key] = r; });
    options(el.region, Object.values(labels).sort(), "All regions"); state.region = el.region.value;
    var inReg = EVERY.filter(function (c) { return !state.region || regionKey(c.r) === regionKey(state.region); });
    options(el.prov, uniq(inReg, "p").sort(), "All provinces");
    state.prov = el.prov.value;
    var inProv = inReg.filter(function (c) { return !state.prov || fold(c.p) === fold(state.prov); });
    options(el.muni, state.prov || state.region ? uniq(inProv, "m").sort() : [], state.prov || state.region ? "All cities / towns" : "Pick a region first");
    state.muni = el.muni.value;
  }

  // Nephrology fellowship training (PSN public list): programs of the hospital on this card, whichever listing leads it.
  var TRAINING = CFG.training || {h:{},regions:[],counts:{}}, trainingTurnedOnHospitals = false;
  function trainingOf(c) {
    var hit = [c].concat(c._optional || []).find(function(r) { return TRAINING.h[r.id]; });
    return hit ? TRAINING.h[hit.id] : null;
  }
  function trainingTotal(kind) { return Object.keys(TRAINING.h).filter(function(id) { return kind === "all" || TRAINING.h[id].indexOf(kind) >= 0; }).length; }
  function syncTraining() {
    if (!el.training) return;
    el.training.value = state.training;
    var note = $("lc-training-note"); note.hidden = !state.training; if (!state.training) return;
    var adult = TRAINING.counts.adult, peds = TRAINING.counts.peds, noPeds = peds - trainingTotal("peds");
    note.innerHTML = "The Finder has the " + trainingTotal("all") + " hospitals named on the " + safeLink(TRAINING.source, "PSN list of accredited institutions") + " (checked " + esc(fmtDate(TRAINING.checked)) + "). Accreditation dates on that list end in " + esc(TRAINING.through.slice(0,4)) + ". PSN counted " + adult + " adult and " + peds + " pediatric programs in December 2026, so at least " + (adult - trainingTotal("adult") + noPeds) + " programs (" + (adult - trainingTotal("adult")) + " adult, " + noPeds + " pediatric) are not shown here.";
  }
  function setTraining(value) {
    state.training = value;
    if (value && !state.hospitals) { trainingTurnedOnHospitals = true; state.hospitals = true; writeShow(); }
    else if (!value && trainingTurnedOnHospitals) { trainingTurnedOnHospitals = false; state.hospitals = false; writeShow(); }
    syncTraining(); if (state.selected) closeCard(); refreshSelects(); update();
    if (value) Promise.resolve(loadType("hospitals")).then(function() { return loadNeededRegions("hospitals", null, TRAINING.regions); }).then(function() { if (state.training === value) update(); }).catch(function() { showStatus(); });
  }

  function matches(c, tokens, hidden) {
    if (state.training) { var programs = trainingOf(c); if (!programs || state.training !== "all" && programs.indexOf(state.training) < 0) return false; }
    if (!hidden && !(state.hd && isHdInquiry(c)) && !services(c).some(function(t) { return state[t]; })) return false;
    if (c._malasakit && !faSub.malasakit && services(c).filter(function(t) { return t !== "assist-local" && state[t]; }).length === 0) return false;
    if (c._type === "assist-local" && !faSub[c._sub]) return false;
    if (state.region && regionKey(c.r) !== regionKey(state.region)) return false;
    if (state.prov && fold(c.p) !== fold(state.prov)) return false;
    if (state.muni && fold(c.m) !== fold(state.muni)) return false;
    if (!el.sector.disabled && state.sector && c.g && c.g !== state.sector) return false;
    if (state.hd && state.year && services(c).indexOf("hd") >= 0) {
      var hdRecord = c._type === "hospitals" ? (c._optional || []).find(function(r) { return r._type === "hd" || !r._type && !r.z; }) || c : c;
      if ((hdRecord.accredited_until || hdRecord.a || "").slice(0, 4) !== state.year) return false;
    }
    if (state.prec === "exact" && !isPrecise(c)) return false;
    if (!tokens.length) return true;
    var query = tokens.join(" "), extra = typeof searchAddresses === "undefined" ? "" : searchAddresses[c.id] || "";
    if (c._searchExtra !== extra) { c._searchExtra = extra; c._searchAddress = expand(extra); }
    if (!c._geoSearch) c._geoSearch = " " + expand([c.m,c.c,c.p,c.r,c.zip].join(" "));
    if (c._barangaySearch == null) c._barangaySearch = expand(c.barangay, true);
    var text = geographicNames.has(query) ? c._geoSearch + (c._barangaySearch === query ? " " + c._barangaySearch : "") : c._h + " " + (c._searchAddress || "");
    for (var i = 0; i < tokens.length; i++) if (text.indexOf(" " + tokens[i]) < 0) return false;
    return true;
  }

  function locationRank(c, tokens) {
    var key = tokens.join(" "); if (c._rankQuery === key) return c._rank;
    if (!tokens.length) return 2;
    function contains(values) { var text = " " + expand(values.filter(Boolean).join(" ")); return tokens.every(function(t) { return text.indexOf(" " + t) >= 0; }); }
    c._rankQuery = key; return c._rank = contains([c.m,c.c,c.p]) ? 0 : contains([c.r]) ? 1 : 2;
  }
  var normalizedQuery = null, normalizedTokens = [];
  function queryTokens() {
    if (normalizedQuery !== state.q) { normalizedQuery = state.q; normalizedTokens = expand(state.q, true).split(" ").filter(Boolean); }
    return normalizedTokens;
  }
  function hasNamedSearch() { return !!(queryTokens().length || state.hereLabel || state.region || state.prov || state.muni || state.training); }
  function mapViewLimited() { return !hasNamedSearch() && (state.areaOnly || phoneMq.matches); }
  var searchNarrow = null;
  function compute(prefiltered) {
    var tokens = queryTokens(), query = tokens.join(" ");
    var scope = JSON.stringify([state.region,state.prov,state.muni,state.sector,state.year,state.prec,state.training,el.sector.disabled,allowedTypes().map(function(t) { return state[t]; }),faSub,geographicNames.has(query),Object.keys(searchAddresses).length]);
    var candidates = searchNarrow && searchNarrow.rows === EVERY && searchNarrow.scope === scope && query.indexOf(searchNarrow.query) === 0 ? searchNarrow.results : EVERY;
    var res = prefiltered || candidates.filter(function (c) { return matches(c, tokens) && (c._type !== "assist-local" || located(c)); });
    searchNarrow = {rows:EVERY,scope:scope,query:query,results:res};
    var note = "";
    if (state.here) {
      res.forEach(function (c) { c._nearD = located(c) ? km(state.here,c) : Infinity; c._d = isPrecise(c) && located(c) ? c._nearD : null; });
      res.sort(function (a, b) { return a._nearD - b._nearD; });
      if (state.nearMode) {
        var within = res.filter(function (c) { return c._nearD <= NEAR_KM; });
        if (!within.length && res.length) {
          within = res.filter(located).slice(0, 5);
          note = "No clinic within " + NEAR_KM + " km (straight-line distance). The 5 nearest are shown.";
        }
        res = within;
      }
    } else {
      EVERY.forEach(function (c) { c._d = null; });
      if (tokens.length) res.sort(function(a,b) { return locationRank(a,tokens) - locationRank(b,tokens); });
      else if (!hasNamedSearch()) centerSort(res);
    }
    state.mapResults = res;
    if (mapViewLimited() && map && mapReady) {
      var b = panelBounds || map.getBounds();
      res = res.filter(function (c) { return !located(c) || b.contains([c.x, c.y]); });
    }
    state.results = res;
    return note;
  }

  // ── list ──────────────────────────────────────────────────────────────────────────────────────────────────
  var expandedHeight = 140;
  function selectedIndex() { return state.results.findIndex(function(c) { return c.id === state.selected; }); }
  function rowTop(i) { return i * rowHeight; }
  function rowAt(y) { return Math.floor(y / rowHeight); }
  function measureExpanded() {} // Details never change index geometry.
  var listDirty = false, rowNodes = new Map();
  var stats = window.__lcStats = {list:0, setData:0, setFilter:0, duringMove:0};
  function listRowHeight() { return (innerWidth <= 1180 || el.panel.clientWidth <= 440 ? 148 : 72) * Math.max(1, Number(document.documentElement.getAttribute("data-text-size") || 100) / 100); }
  var rowHeight = listRowHeight(), overscan = Math.ceil(192 / rowHeight), listStart = -1, listEnd = -1;
  var listScroll = el.list.parentElement, scrollViewport = listScroll.clientHeight;
  var windowVersion = 0;
  function renderWindow(force) {
    if (mapMoving && (!force || gestureMoving)) { listDirty = true; return; }
    stats.list++; if (mapMoving) stats.duringMove++;
    var res = state.results, start = Math.max(0, rowAt(listScroll.scrollTop) - overscan);
    var end = Math.min(res.length, rowAt(listScroll.scrollTop + scrollViewport) + 1 + overscan);
    if (!force && start === listStart && end === listEnd) return;
    var active = document.activeElement, focused = active && active.closest("#lc-list") ? active : null;
    // Keep a focused row mounted during pointer scrolling, without mounting intervening rows.
    var focusId = focused && focused.closest(".lc-row").dataset.id, favoriteFocus = focused && focused.dataset.favoriteId;
    var indices = []; for (var i = start; i < end; i++) indices.push(i);
    var fi = focusId ? res.findIndex(function (c) { return c.id === focusId; }) : -1;
    if (fi >= 0 && indices.indexOf(fi) < 0) indices.push(fi);
    var si = selectedIndex(); if (si >= 0 && indices.indexOf(si) < 0) indices.push(si);
    indices.sort(function (a, b) { return a - b; });
    var nodes = rowNodes;
    var retained = new Set(), cursor = el.list.firstChild;
    var version = ++windowVersion;
    chunkRows(indices, function (i) {
      var c = res[i], row = nodes.get(c.id);
      var html = rowHtml(c);
      if (!row) { var holder = document.createElement("ol"); holder.innerHTML = html; row = holder.firstChild; row._html = html; rowNodes.set(c.id, row); }
      else if (row._html !== html) { var holder = document.createElement("ol"); holder.innerHTML = html; row.replaceChildren.apply(row, Array.from(holder.firstChild.childNodes)); row._html = html; }
      retained.add(row);
      var top = (i * rowHeight) + "px";
      if (row.style.top !== top) row.style.top = top;
      if (row.getAttribute("aria-posinset") !== String(i + 1)) row.setAttribute("aria-posinset", i + 1);
      if (row.getAttribute("aria-setsize") !== String(res.length)) row.setAttribute("aria-setsize", res.length);
      var button = row.querySelector("button"), expanded = c.id === state.selected && detailsExpanded;
      if (button.getAttribute("aria-expanded") !== String(expanded)) button.setAttribute("aria-expanded", String(expanded));
      if (!button.hasAttribute("aria-controls")) button.setAttribute("aria-controls", "lc-expanded-dialog");
      var height = rowHeight + "px";
      if (row.style.height !== height) row.style.height = height;

      if (row !== cursor) el.list.insertBefore(row, cursor);
      cursor = row.nextSibling;
    }, function() {
    nodes.forEach(function(row) { if (!retained.has(row)) { if (row.contains(el.card)) el.panel.appendChild(el.card); row.remove(); rowNodes.delete(row.dataset.id); } });
    el.list.style.height = (res.length * rowHeight) + "px";
    if (focused && document.contains(focused) && document.activeElement !== focused) focused.focus({preventScroll: true});
    else if (favoriteFocus && document.activeElement === document.body) { var focusedRow = nodes.get(favoriteFocus), star = focusedRow && focusedRow.querySelector("[data-favorite-id]"); if (star) star.focus({preventScroll:true}); }
    listStart = start; listEnd = end;
    }, function() { return version === windowVersion && !gestureMoving; }, 20);
  }
  function revealRow(id, focus) {
    var i = state.results.findIndex(function (c) { return c.id === id; });
    if (i < 0) return;
    listScroll.scrollTop = rowTop(i); renderWindow(true);
    if (focus) { var row = rowNodes.get(id); if (row) row.querySelector("button").focus({preventScroll: true}); }
  }
  listScroll.addEventListener("scroll", function () { renderWindow(false); }, {passive: true});
  if (window.ResizeObserver) { new ResizeObserver(function (entries) { scrollViewport = entries[0].contentRect.height; renderWindow(true); }).observe(listScroll); new ResizeObserver(measureExpanded).observe(el.card); }
  el.card.addEventListener("toggle", measureExpanded, true);
  el.list.addEventListener("keydown", function (e) {
    var button = e.target.closest(".lc-open"); if (!button) return;
    var i = state.results.findIndex(function (c) { return c.id === button.dataset.id; }), next = i;
    if (e.key === "ArrowDown") next++;
    else if (e.key === "ArrowUp") next--;
    else if (e.key === "Home") next = 0;
    else if (e.key === "End") next = state.results.length - 1;
    else return;
    if (next >= 0 && next < state.results.length) { e.preventDefault(); revealRow(state.results[next].id, true); }
  });
  // Published compact contacts must work before any presentation chunk arrives.
  function immediatePhone(c) {
    var migrated = (c.phone_migrations || []).find(function(value) { return /^\+632\d{8}$/.test(value.tel || ""); });
    if (migrated) return migrated.tel;
    var values = [];
    [c].concat(c._optional || []).forEach(function(r) {
      (r.t || []).forEach(function(t) { values.push(t[0]); if (t[1]) values.push(t[1]); });
      if (r.phone) values.push(r.phone);
    });
    if (c.public_phone && c.public_contact_source_url && c.public_contact_source_name && !/google|maps\.app|goo\.gl/i.test(c.public_contact_source_url + c.public_contact_source_name)) values.push(c.public_phone);
    if (window.normalizePhone) {
      for (var i = 0; i < values.length; i++) {
        var normalized = window.normalizePhone(values[i],c.m || c.c,c.p);
        var found = normalized.tel || normalized.numbers && (normalized.numbers.find(function(n) { return n.tel; }) || {}).tel;
        if (found) return found;
      }
      return "";
    }
    // Build-time normalized contacts remain usable before the formatter arrives.
    var published = (c.phone_overrides || []).find(function(v) { return /^\+63\d{9,10}$/.test(v.phone_tel || "") && v.original && values.some(function(raw) { return String(raw || "").indexOf(v.original) >= 0; }); });
    if (published) return published.phone_tel;
    for (var j = 0; j < values.length; j++) {
      var parts = String(values[j] || "").split(/[;\n/,|&]|\s+or\s+/i);
      for (var k = 0; k < parts.length; k++) {
        var first = parts[k].split(/(?:loc(?:al)?\.?|ext\.?)/i)[0].trim().replace(/^(?:(?:tel(?:ephone)?|phone|mobile|cell(?:phone)?|cp|fax|HF)\b\.?\s*(?:no(?:s)?\.?|numbers?)?\s*[:#.-]?\s*)+/i, '').replace(/^(\d{7,12})\.0$/, '$1').replace(/^\+\s+/, '+').replace(/[ ()-]/g, "");
        if (/^0(?:9\d{9}|89\d{8})$/.test(first)) return "+63" + first.slice(1);
        if (/^\+63(?:9\d{9}|89\d{8})$/.test(first)) return first;
        var national = first.replace(/^(?:0063|\+?63)/, "").replace(/^0/, ""), coded = /^(?:0063|\+?63|0\d)/.test(first) || /^[3-8]\d{8}$/.test(first);
        if (coded && /^(?:9\d{9}|89\d{8})$/.test(national)) return "+63" + national;
        var code = coded && (CFG.phoneAreaCodes || []).find(function(area) { return national.indexOf(area.slice(1)) === 0 && national.length === area.length - 1 + (area === "02" ? 8 : 7); });
        if (code) return "+63" + national;
      }
    }
    return "";
  }
  function immediateActions(c) {
    var phone = immediatePhone(c), destination = buildingPin(c) ? c.y + ',' + c.x : [c.n,c.s || c._publishedAddress,c.m || c.c,c.p,'Philippines'].filter(Boolean).join(', ');
    return '<div class="lc-panel-actions" data-panel-actions="' + esc(c.id) + '">' + (phone ? '<a class="lc-btn lc-call" data-testid="locator-details-call" href="tel:' + esc(phone) + '">' + actionIcon('call') + ' Call</a>' : '') + '<a class="lc-btn lc-directions" data-testid="locator-details-directions" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&amp;destination=' + encodeURIComponent(destination) + '">' + actionIcon('directions') + ' Directions</a></div>';
  }
  function immediateCard(c) {
    return '<header class="lc-facility-header"><div><h2 class="lc-cn">' + esc(c._name || displayName(c)) + '</h2><p>' + esc(formatAddress([c.m || c.c,c.r].filter(Boolean).join(' · '))) + '</p>' + badgesHtml(c) + '</div></header>' + immediateActions(c) + '<p role="status">Loading facility details…</p>';
  }
  function tileDirections(c) {
    return '<details class="lc-map-choice lc-map-compact" data-tile-center="' + esc(c.id) + '"><summary class="lc-btn lc-directions" data-testid="locator-tile-directions" aria-label="Directions to ' + esc(c._name || displayName(c)) + '">' + actionIcon('directions') + '</summary><div class="lc-map-options">' + immediateActions(c) + '</div></details>';
  }
  document.addEventListener('toggle', function(e) {
    var node = e.target, id = node.dataset && node.dataset.tileCenter;
    if (!id || !node.open || node.dataset.ready) return;
    ensureCard().then(function() { if (!node.isConnected) return; var holder = document.createElement('div'); holder.innerHTML = directionsChooser(BYID[id], true); var options = holder.querySelector('.lc-map-options'); if (options) { node.querySelector('.lc-map-options').replaceWith(options); node.dataset.ready = 'true'; } }).catch(function() { node.querySelector('.lc-map-options').insertAdjacentHTML('beforeend', '<p>More map options could not load. Close and reopen to retry.</p>'); });
  }, true);
  function rowHtml(c) {
    var key = [!!cardModule, !!savedCenters[c.id], services(c).join(","), c.hospital_level, markerType(c), c._name, c.t, c.phone, c.m, c.c, c.p, c.g].join("|");
    if (c._rowKey === key) return c._rowHtml;
    c._rowKey = key;
    return c._rowHtml = buildRowHtml(c);
  }
  function buildRowHtml(c) {
    var name = c._name || displayName(c), raw = (c.t || [])[0], dial = cardModule ? null : immediatePhone(c);
    var phone = cardModule ? contacts(c).phones[0] : dial ? [dial.replace(/^\+63(9\d{2}|89\d)(\d{3})(\d{4})$/, "+63 $1 $2 $3").replace(/^\+63(2)(\d{4})(\d{4})$/, "+63 $1 $2 $3").replace(/^\+63([3-8]\d)(\d{3})(\d{4})$/, "+63 $1 $2 $3"), dial] : null;
    return '<li class="lc-row" data-testid="locator-result-row" data-id="' + esc(c.id) + '"><button type="button" class="lc-open" data-testid="locator-tile-details" data-id="' + esc(c.id) + '">' + markerSvg(markerType(c) === "hd" && c.g === "G" ? "hd-public" : markerType(c)) + '<span class="lc-tile-copy"><span class="lc-rn">' + esc(name) + '</span><span class="lc-rm"><span class="lc-city">' + esc(displayName({n:c.m || c.c || c.p || ''})) + '</span>' + badgesHtml(c) + '</span></span></button><div class="lc-tile-actions">' + (phone ? '<a class="lc-btn" data-testid="locator-tile-call" aria-label="Call ' + esc(name) + '" href="tel:' + esc(phone[1]) + '" title="' + esc(phone[0] + (phone[2] && phone[2] !== phone[0] ? ' · Published: ' + phone[2] : '')) + '">' + actionIcon('call') + '</a>' : '') + tileDirections(c) + favoriteButton(c) + '</div></li>';
  }

  function countDetail(parts) {
    var head = el.count.parentElement, btn = $("lc-count-more"), box = $("lc-count-detail");
    if (!btn && head) {
      btn = document.createElement("button"); btn.type = "button"; btn.id = "lc-count-more"; btn.className = "lc-count-more";
      btn.setAttribute("aria-expanded", "false"); btn.setAttribute("aria-controls", "lc-count-detail"); btn.textContent = "Details";
      box = document.createElement("span"); box.id = "lc-count-detail"; box.className = "lc-count-detail"; box.hidden = true;
      btn.addEventListener("click", function() { var open = btn.getAttribute("aria-expanded") !== "true"; btn.setAttribute("aria-expanded", String(open)); box.hidden = !open; });
      head.appendChild(btn); head.appendChild(box);
    }
    if (!btn) return;
    var text = parts.join(" · ");
    if (box.textContent !== text) box.textContent = text;
    btn.hidden = !parts.length; if (!parts.length) box.hidden = true; else box.hidden = btn.getAttribute("aria-expanded") !== "true";
  }
  // Without a search or a chosen place the list followed the data order (province, then city, A-Z), so it always
  // opened on Caloocan. Order it by distance from the map center instead; nothing on the card claims a distance.
  function centerSort(rows) {
    if (!map || !mapReady || !rows || rows.length < 2) return rows;
    var ctr = map.getCenter(), k = Math.cos(ctr.lat * Math.PI / 180);
    rows.forEach(function(c) { c._cd = located(c) ? Math.pow((c.x - ctr.lng) * k, 2) + Math.pow(c.y - ctr.lat, 2) : Infinity; });
    return rows.sort(function(a, b) { return a._cd - b._cd; });
  }
  var renderedIds = "";
  function syncSearchClear() { if (el.clearSearch) el.clearSearch.hidden = !el.q.value.length; }
  function renderList(note) {
    syncSearchClear();
    var res = state.results;
    var parts = [];
    if (state.q) parts.push("matching “" + state.q + "”");
    if (state.muni) parts.push("in " + state.muni); else if (state.prov) parts.push("in " + state.prov); else if (state.region) parts.push("in " + state.region);
    if (state.sector) parts.push(state.sector === "G" ? "government" : "private");
    if (state.nearMode && state.here && !note) parts.push("within " + NEAR_KM + " km of " + (state.hereLabel || "you"));
    if (mapViewLimited()) parts.push("in the map view");
    var nz = res.filter(function (c) { return c.z; }).length, nc = res.length - nz;
    var head = num(nc) + (nc === 1 ? " clinic" : " clinics") +
      (nz ? " and Z Benefits: " + num(nz) + " facilities; some offer both" : "") + (parts.length ? " " + parts.join(", ") : "");
    var unmapped = res.filter(function(c) { return !located(c); }).length;
    // Dec 18 2026 review: the count line wrapped to five lines on phones. One short line; the breakdown sits behind "Details".
    var countText = num(res.length) + (res.length === 1 ? " center" : " centers") + (queryTokens().length ? " matching your search" : state.hereLabel ? " within " + NEAR_KM + " km of " + state.hereLabel : state.training && !state.region && !state.prov && !state.muni ? " with nephrology training" : hasNamedSearch() ? " in the selected area" : mapViewLimited() ? " in this view" : " listed");
    var countParts = [];
    if (unmapped) countParts.push(num(unmapped) + " not on the map");
    if (state.hd) {
      var inquiryCount = res.filter(isHdInquiry).length;
      if (inquiryCount) countParts.push(num(res.filter(function(c) { return services(c).indexOf("hd") >= 0; }).length) + " listed for hemodialysis", num(inquiryCount) + (inquiryCount === 1 ? " Level 3 hospital to ask (hemodialysis not confirmed)" : " Level 3 hospitals to ask (hemodialysis not confirmed)"));
    }
    if (!hasNamedSearch() && !mapViewLimited() && map && mapReady) countParts.push("Nearest to the map center first");
    countDetail(countParts);
    var searching = hasNamedSearch(), searchScopeNote = $("lc-search-scope-note");
    el.area.disabled = searching;
    if (!searchScopeNote) {
      searchScopeNote = document.createElement("p"); searchScopeNote.id = "lc-search-scope-note"; searchScopeNote.className = "lc-small";
      searchScopeNote.textContent = "A text search or selected area looks beyond the map view. Your other filters still apply.";
      var areaLabel = el.area.closest("label"); if (areaLabel) areaLabel.insertAdjacentElement("afterend", searchScopeNote);
      el.area.setAttribute("aria-describedby", searchScopeNote.id);
    }
    searchScopeNote.hidden = !searching;
    if (el.count.textContent !== countText) el.count.textContent = countText;
    el.msg.hidden = !note && res.length > 0;
    if (!res.length) {
      el.msg.innerHTML = '<p><b>No facilities match.</b> Clear the filters, or search for a nearby city or province. Use the home-city lookup for assistance offices without verified map locations.</p>' +
        '<button type="button" class="lc-btn" data-act="clear">Clear filters</button>';
    } else if (note) {
      el.msg.innerHTML = "<p>" + esc(note) + "</p>";
    }
    announce(head + (note ? ". " + note : ""));
    var ids = res.map(function(c) { return c.id; }).join("|");
    if (ids !== renderedIds) { renderedIds = ids; if (!state.selected && listScroll.scrollTop) listScroll.scrollTop = 0; renderWindow(true); }
    showStatus();
  }

  var hospitalSelection = false, pendingScopeFit = false;
  // An open card's header icon follows the selected filters too (same role as its map pin).
  function refreshCardRole() {
    var c = state.selected && BYID[state.selected], head = c && document.querySelector(".lc-facility-header"), icon = head && head.querySelector("svg.lc-marker-icon");
    if (!icon) return;
    var type = c._type === "assist-local" ? c._sub || "assist-local" : markerType(c);
    if (type === "hd" && c.g === "G") type = "hd-public";
    if (icon.getAttribute("data-marker-type") === type) return;
    icon.outerHTML = markerSvg(type);
    head.style.setProperty("--lc-type-color", "var(--lc-marker-" + (markerColors[type] ? type : "hd") + ")");
  }
  function update(opts) {
    refreshCardRole();
    var hospitalSelected = !!state.hospitals;
    if (hospitalSelected !== hospitalSelection) window.dispatchEvent(new CustomEvent("lc:hospital-selection", {detail:{selected:hospitalSelected}}));
    hospitalSelection = hospitalSelected;
    if (gestureMoving) { updateDirty = true; return; }
    if (!hasNamedSearch()) pendingScopeFit = false;
    else if (!(opts && opts.keepMap)) pendingScopeFit = true;
    if (opts && opts.viewportOnly && hasNamedSearch()) opts = Object.assign({}, opts, {viewportOnly:false});
    if (opts && opts.chunked) {
      var version = ++updateVersion, rows = [], tokens = queryTokens();
      var valid = function() { if (gestureMoving) { updateDirty = true; return false; } return version === updateVersion; };
      if (!opts.keepMap) refreshRegions();
      var viewportOnly = opts.viewportOnly && state.mapResults;
      var bounds = mapViewLimited() && map && mapReady ? panelBounds || map.getBounds() : null;
      chunkRows(viewportOnly || EVERY, function(c) {
        if (viewportOnly ? !bounds || !located(c) || bounds.contains([c.x,c.y]) : matches(c,tokens) && (c._type !== "assist-local" || located(c))) rows.push(c);
      }, function() {
        var note = "";
        if (viewportOnly) state.results = state.here || hasNamedSearch() ? rows : centerSort(rows);
        else {
          var all = EVERY; EVERY = rows;
          try { note = compute(rows); } finally { EVERY = all; searchNarrow = null; }
        }
        finishUpdate(opts, note, valid);
      }, valid);
      return;
    }
    ++updateVersion;
    refreshRegions();
    var note = compute();
    finishUpdate(opts, note);
  }
  function finishUpdate(opts, note, valid) {
    if (state.selected && !state.results.some(function(c) { return c.id === state.selected; })) {
      closeCard(true);
      idleJob("filtered-url", function() { if (!state.selected) { var url = new URL(location.href); url.searchParams.delete("c"); history.replaceState({}, "", url.pathname + url.search); } });
    }
    window.dispatchEvent(new CustomEvent("rcm:locator-results"));
    var sameIds = renderedIds === state.results.map(function(c) { return c.id; }).join("|");
    if (opts && opts.viewportOnly && sameIds) { showStatus(); return; }
    function list() { if (!valid || valid()) renderList(note); }
    if (opts && opts.chunked && !opts.interactive) idleJob("update-list", list); else list();
    // Viewport changes never change the source collection or marker types.
    if (!(opts && opts.viewportOnly)) idleJob("update-map", function() { if (!valid || valid()) scheduleMap(!!(opts && opts.keepMap) && !pendingScopeFit); });
  }

  var cardModule = window.RCMLocatorCard ? window.RCMLocatorCard(cardContext) : null, cardLoading = null, pendingCard = 0;
  function refreshToolLayout() {
    var nextRowHeight = listRowHeight();
    app.classList.toggle("lc-roomy-rows", nextRowHeight >= 148 * Math.max(1, Number(document.documentElement.getAttribute("data-text-size") || 100) / 100));
    if (rowHeight !== nextRowHeight) { rowHeight = nextRowHeight; overscan = Math.ceil(192 / rowHeight); listStart = listEnd = -1; renderList(); refreshListViewport(); }
    var portrait = innerWidth <= 1180 && innerHeight > innerWidth;
    app.classList.toggle("lc-portrait-tablet", portrait);
    var legend = $("lc-pop-map-legend");
    if (legend) (portrait || innerWidth <= 640 ? $("lc-details") : document.querySelector(".lc-mapwrap")).appendChild(legend);
    window.dispatchEvent(new CustomEvent("lc:layout"));
    requestAnimationFrame(function() { if (map) map.resize(); finishPanelResize(); });
  }
  function syncTiltButton() {
    var button = $("lc-tilt"); if (!button) return;
    button.disabled = !map || !mapReady;
    var tilted = !!map && map.getPitch() > 5, label = tilted ? "Show top view" : "Show tilted view";
    if (button.getAttribute("aria-label") !== label) {
      button.setAttribute("aria-label", label); button.setAttribute("aria-pressed", String(tilted)); button.title = label;
      button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">' + (tilted ? '<ellipse cx="12" cy="12" rx="9" ry="4"/>' : '<circle cx="12" cy="12" r="9"/>') + '</svg>';
    }
  }
  function setupToolLayout() {
    var legend = $("lc-pop-map-legend");
    if (legend && legend.tagName !== "DETAILS") {
      var fold = document.createElement("details"); fold.id = legend.id; fold.className = legend.className; fold.hidden = legend.hidden;
      fold.innerHTML = '<summary>Population key</summary>' + legend.innerHTML; legend.replaceWith(fold);
    }
    var last = "";
    function layout(force) {
      var mode = (innerWidth <= 640 ? "phone" : innerWidth < 820 ? "narrow" : innerWidth <= 1180 ? "tablet" : "desktop") + (innerHeight > innerWidth ? "-portrait" : "-landscape");
      if (force === true || mode !== last) { last = mode; refreshToolLayout(); }
    }
    document.addEventListener("rc-textsizechange", function() { layout(true); });
    window.addEventListener("orientationchange", function() { layout(true); });
    window.addEventListener("resize", function() { layout(); });
    if (window.visualViewport) window.visualViewport.addEventListener("resize", function() { layout(true); });
    function fullscreenOn() { return document.fullscreenElement === app || app.classList.contains("lc-touch-fullscreen"); }
    var appearanceMoves = [];
    function adoptAppearance(node) {
      if (!node || app.contains(node) || !node.parentNode) return;
      var anchor = document.createComment("Finder fullscreen appearance position"), parent = node.parentNode, focused = document.activeElement;
      parent.insertBefore(anchor, node); appearanceMoves.push({node:node, anchor:anchor, parent:parent}); app.appendChild(node);
      var target = node.contains(focused) ? focused : node.id === "rc-appearance" && !node.hidden ? node.querySelector('[data-rc-theme][aria-checked="true"]') : null;
      if (target) target.focus({preventScroll:true});
    }
    function syncFullscreenAppearance() {
      if (fullscreenOn()) {
        var trigger = $("darkToggle"), wrapper = trigger && trigger.closest(".float-controls");
        adoptAppearance(wrapper || trigger); adoptAppearance($("rc-appearance"));
      } else {
        var focused = document.activeElement;
        appearanceMoves.splice(0).reverse().forEach(function(entry) {
          if (entry.anchor.parentNode) entry.anchor.replaceWith(entry.node);
          else if (entry.parent.isConnected) entry.parent.appendChild(entry.node);
        });
        if (focused && focused.isConnected && focused !== document.activeElement) focused.focus({preventScroll:true});
      }
    }
    // The shared appearance engine creates its popover on first use.
    new MutationObserver(function() { if (fullscreenOn()) syncFullscreenAppearance(); }).observe(document.body, {childList:true});
    document.addEventListener("keydown", function(e) {
      var panel = $("rc-appearance");
      if (!fullscreenOn() || !panel || panel.hidden) return;
      if (e.key === "Escape") { e.preventDefault(); e.stopImmediatePropagation(); var close = panel.querySelector("[data-rc-close]"); if (close) close.click(); }
      else if (e.key === "Tab" && panel.contains(document.activeElement)) {
        var nodes = Array.from(panel.querySelectorAll("button,[href],[tabindex]")).filter(function(node) { return !node.disabled && node.tabIndex >= 0 && !node.closest("[hidden]"); });
        var first = nodes[0], last = nodes[nodes.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        e.stopImmediatePropagation();
      }
    }, true);
    function paintViewToggle(button, nativeView, active, label) {
      button.setAttribute("aria-pressed", String(active)); button.setAttribute("aria-label", label); button.title = label;
      var key = (nativeView ? "fullscreen" : "expand") + (active ? "-exit" : "-enter");
      if (button.dataset.viewIcon === key) return;
      button.dataset.viewIcon = key;
      var paths = nativeView
        ? (active ? '<path d="M3 8h5V3m8 0v5h5M8 21v-5H3m18 0h-5v5"/>' : '<path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5"/>')
        : (active ? '<path d="m3 3 6 6M4 9h5V4m12-1-6 6m0-5v5h5M3 21l6-6m-5 0h5v5m12 1-6-6m0 5v-5h5"/>' : '<rect x="9" y="9" width="6" height="6" rx="1.5"/><path d="M8 8 3 3m0 5V3h5M16 8l5-5m-5 0h5v5M8 16l-5 5m0-5v5h5M16 16l5 5m-5 0h5v-5"/>');
      button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + paths + '</svg>';
    }
    function syncFullscreen() {
      var button = $("lc-fullscreen"), on = fullscreenOn();
      if (button) paintViewToggle(button, false, on, on ? "Exit expanded map" : "Expand map");
      var nativeButton = $("lc-native-fullscreen");
      if (nativeButton) { nativeButton.hidden = !on; paintViewToggle(nativeButton, true, document.fullscreenElement === app, document.fullscreenElement === app ? "Exit fullscreen" : "Enter fullscreen"); }
      syncFullscreenAppearance();
      layout(true);
    }
    function setTouchFullscreen(on) {
      app.classList.toggle("lc-touch-fullscreen", on);
      document.documentElement.classList.toggle("lc-touch-fullscreen-lock", on);
      syncFullscreen();
      window.dispatchEvent(new Event("resize"));
    }
    document.addEventListener("fullscreenchange", syncFullscreen);
    document.addEventListener("keydown", function(e) { if (e.key === "Escape" && document.fullscreenElement !== app && app.classList.contains("lc-touch-fullscreen") && !document.querySelector("#vid-lb.open,#lc-needs[open],#lc-expanded-dialog,.atl-drw.atl-open")) setTouchFullscreen(false); }, true);
    // Map pans must not chain into page overscroll. Browser/OS escape gestures
    // remain browser-owned; touch devices use a viewport overlay instead.
    el.map.addEventListener("touchmove", function(e) { if (fullscreenOn() && e.cancelable) e.preventDefault(); }, {passive:false});
    {
      var button = document.createElement("button"); button.id = "lc-fullscreen"; button.className = "lc-btn lc-fullscreen";
      button.type = "button"; paintViewToggle(button, false, false, "Expand map");
      button.addEventListener("click", function() {
        if (document.fullscreenElement === app) { var exit = document.exitFullscreen(); if (exit && exit.catch) exit.catch(function() {}); }
        setTouchFullscreen(!app.classList.contains("lc-touch-fullscreen"));
      });
      document.querySelector(".lc-mapwrap").appendChild(button);
      if (document.fullscreenEnabled && app.requestFullscreen) {
        var nativeButton = document.createElement("button"); nativeButton.id = "lc-native-fullscreen"; nativeButton.className = "lc-btn lc-native-fullscreen";
        nativeButton.type = "button"; nativeButton.hidden = true; paintViewToggle(nativeButton, true, false, "Enter fullscreen");
        nativeButton.addEventListener("click", function() {
          var result = document.fullscreenElement === app ? document.exitFullscreen() : app.requestFullscreen();
          if (result && result.catch) result.catch(function() { toast("Fullscreen is unavailable. The expanded map is still open."); });
        });
        document.querySelector(".lc-mapwrap").appendChild(nativeButton);
      }
    }
    var tiltButton = document.createElement("button"); tiltButton.id = "lc-tilt"; tiltButton.className = "lc-btn lc-tilt-button"; tiltButton.type = "button";
    tiltButton.addEventListener("click", function() { if (map && mapReady) map.easeTo({pitch:map.getPitch() > 5 ? 0 : 45,duration:reduce ? 0 : 350}); });
    document.querySelector(".lc-mapwrap").appendChild(tiltButton); syncTiltButton();
    [[".lc-search","locator-search-row"],[".lc-quick","locator-title-row"],["#lc-count","locator-count-note"],["#lc-pop-map-legend","locator-pop-legend"],["#lc-map","locator-map"],["#lc-details","locator-filters"],["#lc-centers","locator-index"]].forEach(function(pair) { var node = document.querySelector(pair[0]); if (node) node.dataset.testid = pair[1]; });
    layout(true);
  }
  function cardContext() { return {favoriteButton, NHFR_TYPES, META, ZMETA, typeMeta, services, esc, safeLink, displayName, formatAddress, markerColors, markerSvg, badgesHtml, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref, allowedTypes, state, copy, address, zLabel, fmtDate, SITE, today, actionIcon, markerType, trainingOf, TRAINING}; }
  function ensureCard() {
    if (cardModule) return Promise.resolve(cardModule);
    if (!cardLoading) cardLoading = Promise.all([
      loadScript(CFG.cardScript),
      window.normalizePhone ? Promise.resolve() : loadScript(CFG.phoneScript).catch(function() { /* Published dial values remain usable offline. */ })
    ]).then(function() { cardModule = window.RCMLocatorCard(cardContext); return cardModule; }).catch(function(error) { cardLoading = null; throw error; });
    return cardLoading;
  }

  // ── card ──────────────────────────────────────────────────────────────────────────────────────────────────
  function cardHtml(c) { return !cardModule ? immediateCard(c) : c._type ? optionalCard(c) : editorialCard(c); }

  function panelActions() { return cardModule.panelActions.apply(null, arguments); }
  var pendingExpandClose = false;
  var detailsExpanded = false, expandFocus = null, resizeTimer = 0;
  function expandedControls() {
    return '<div class="lc-expand-tools"><button type="button" class="lc-btn" data-act="expand" aria-label="Expand details" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 3H3v5M3 3l7 7M16 21h5v-5m0 5-7-7M16 3h5v5m0-5-7 7M8 21H3v-5m0 5 7-7"/></svg> Expand</button><button type="button" class="lc-linkbtn" data-act="expand">More details</button></div>';
  }
  function finishPanelResize() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function() { app.classList.remove("lc-panel-resizing"); if (map && mapReady) { map.resize(); var c = BYID[state.selected]; if (c && located(c)) map.easeTo({center:[c.x,c.y],padding:mapPadding(),duration:reduce ? 0 : 200}); } }, reduce ? 0 : 230);
  }
  var headerHeight = -1;
  function measureSiteHeader(entries) {
    var siteHeader = document.querySelector(".site-header");
    var height = entries && entries[0] ? entries[0].borderBoxSize && entries[0].borderBoxSize[0] ? entries[0].borderBoxSize[0].blockSize : entries[0].contentRect.height : siteHeader ? siteHeader.getBoundingClientRect().height : 56;
    if (height !== headerHeight) { headerHeight = height; document.documentElement.style.setProperty("--lc-header-height", height + "px"); }
  }
  function setExpanded(on, fromHistory) {
    if (!state.selected || detailsExpanded === on) return;
    detailsExpanded = on;
    syncSelectedOverlay();
    document.documentElement.classList.toggle("lc-card-link", on);
    if (on) { expandFocus = document.activeElement; }
    app.classList.toggle("lc-card-expanded", on);
    app.classList.add("lc-panel-resizing");
    var modal = $("lc-expanded-dialog");
    if (modal) modal.remove();
    el.card.querySelectorAll('[data-act="expand"]').forEach(function(button) {
      button.setAttribute("aria-expanded", String(on)); button.setAttribute("aria-label", on ? "Collapse details" : "Expand details");
      if (!button.classList.contains("lc-linkbtn")) button.lastChild.textContent = on ? " Collapse" : " Expand";
    });
    if (on) {
      modal = document.createElement("div"); modal.id = "lc-expanded-dialog"; modal.className = "lc-expanded-dialog";
      modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); modal.setAttribute("aria-labelledby", "lc-expanded-name");
      modal.dataset.testid = 'locator-details-panel';
      modal.innerHTML = '<button type="button" class="lc-btn lc-panel-close" data-testid="locator-details-close" data-act="collapse" aria-label="Close details">✕</button>' + el.card.innerHTML;
      modal.querySelectorAll('[aria-controls]').forEach(function(node) { node.setAttribute('aria-controls', 'expanded-' + node.getAttribute('aria-controls')); });
      modal.querySelectorAll('[id]').forEach(function(node) { node.id = "expanded-" + node.id; });
      modal.querySelector('.lc-cn').id = "lc-expanded-name";
      modal.querySelectorAll('.lc-cardtop,.lc-expand-tools').forEach(function(node) { node.remove(); });
      var header = document.createElement("header"); header.className = "lc-panel-header";
      header.append(modal.querySelector('.lc-panel-close'), modal.querySelector('.lc-facility-header'));
      modal.prepend(header);
      app.appendChild(modal); $("lc-centers").inert = true; $("lc-details").inert = true; document.querySelector(".lc-mapwrap").inert = phoneMq.matches;
      el.card.hidden = true;
      afterInput(function() { idleJob("dialog-focus", function() { if (modal.isConnected) modal.querySelector("button").focus({preventScroll:true}); }); });
    } else { $("lc-centers").inert = false; $("lc-details").inert = false; document.querySelector(".lc-mapwrap").inert = false; }
    if (!on && expandFocus && document.contains(expandFocus)) expandFocus.focus({preventScroll:true});
    if (!fromHistory) {
      var url = new URL(location.href); url.searchParams.set("c",state.selected);
      if (on) { url.searchParams.set("card","1"); history.pushState({c:state.selected,lcTile:true,lcExpanded:true,lcList:listMemory},"",url.pathname + url.search); }
      else { url.searchParams.delete("card"); history.replaceState({c:state.selected,lcTile:true,lcList:listMemory},"",url.pathname + url.search); }
    }
    if (typeof renderWindow === "function") renderWindow(true);
    measureExpanded(); finishPanelResize();
    window.dispatchEvent(new CustomEvent("rcm:locator-card", {detail:BYID[state.selected]}));
    if (on && cardModule) idleJob("expanded-context", function() { if (detailsExpanded && state.selected) loadExpandedContext(BYID[state.selected]); });
    if (window.lcSyncDrawers) window.lcSyncDrawers();
  }
  function collapseExpanded() { var back = history.state && (history.state.lcExpanded || history.state.lcTile); pendingExpandClose = !!back; setExpanded(false, true); if (window.lcSyncDrawers) window.lcSyncDrawers(); if (back) history.back(); }
  function loadExpandedContext(c) {
    var types = ["yakap","gamot"].concat(state.tbdots || (c.zp || []).some(function(p) { return p.indexOf("kt") === 0; }) ? ["tbdots"] : []).concat(faEnabled ? ["assist-local"] : []);
    var related = services(c).indexOf("kt") >= 0 ? ["laboratories","blood"] : ["laboratories","hospitals"]; // every facility type lists nearby hospitals and laboratories (Dec 14 2026)
    types = types.concat(related);
    Promise.all(types.map(function(type) { return Promise.resolve(loadType(type,{lng:c.x,lat:c.y})).then(function() { return NHFR_TYPES.indexOf(type) >= 0 ? loadNeededRegions(type,{lng:c.x,lat:c.y}) : null; }); })).then(function() {
      if (state.selected !== c.id) return;
      var root = $("lc-expanded-dialog") || el.card, slot = root.querySelector('.lc-expanded-context');
      if (!slot) return;
      slot.hidden = false; slot.style.display = "block";
      var records = [];
      EVERY.forEach(function(record) { records.push(record); records.push.apply(records, record._optional || []); });
      var seen = new Set(), existingDetails = new Map();
      root.querySelectorAll("[data-detail-id]").forEach(function(node) { existingDetails.set(node.dataset.detailId, node); });
      slot.innerHTML = '<h3><span aria-hidden="true">⌖</span> Near this center</h3><p>Transport stops appear after turning on Transport in Filters. Distances are shown only for precisely located centers.</p>' + records.filter(function(record) {
        if (record.id === c.id || seen.has(record.id) || types.indexOf(record._type) < 0) return false;
        seen.add(record.id);
        var existing = existingDetails.get(record.id);
        if (existing && !slot.contains(existing)) return false;
        return NHFR_TYPES.indexOf(record._type) >= 0 ? located(c) && located(record) && km(c,record) <= NEAR_KM : record._type === "assist-local" ? fold(record.m) === fold(c.m) : serviceKey(record) === serviceKey(c);
      }).sort(function(a,b) { return located(c) && located(a) && located(b) ? km(c,a)-km(c,b) : 0; }).filter(function(record,i,rows) { return NHFR_TYPES.indexOf(record._type) < 0 || rows.slice(0,i).filter(function(r) { return r._type === record._type; }).length < 3; }).map(function(record) {
        // Each nearby listing starts folded (William, Dec 7 2026): kind, name and distance; tap to open the full card.
        var kind = (record._type === 'assist-local' || NHFR_TYPES.indexOf(record._type) >= 0 ? 'Near this center: ' : ((record.facility_id && record.facility_id === c.facility_id) || record._publishedAddress && fold(record._publishedAddress) === fold(c.s) ? 'Same facility: ' : 'Possible match: ')) + TYPE_NAMES[record._type];
        var dist = located(c) && located(record) && isPrecise(c) && isPrecise(record) ? km(c,record) : null; // town or barangay centers would read "0 m away"
        return '<details class="lc-grp lc-near-item"><summary><span class="lc-near-kind">' + esc(kind.replace(/^Near this center: /, '')) + '</span><span class="lc-near-name">' + esc(displayName(record)) + '</span>' + (dist != null ? '<span class="lc-near-dist">' + (dist < 1 ? Math.round(dist * 1000) + ' m' : dist.toFixed(1) + ' km') + ' away</span>' : '') + '</summary>' + optionalCard(record).replace(/<div class="lc-cardtop">.*?<\/div>/, "").replace(/<label for="lc-home-city">[\s\S]*?<div id="lc-home-results"><\/div>/, "") + (CFG.places && record._type === "hospitals" ? '<div class="lc-grp lc-weather-card lc-weather-near" hidden data-wid="' + esc(record.id) + '" data-x="' + (located(record) ? record.x : "") + '" data-y="' + (located(record) ? record.y : "") + '"></div>' : '') + '</details>';
      }).join("") + (faEnabled ? '<section class="lc-grp"><h3>Depends on where you live</h3><p>Assistance eligibility follows your own home city or municipality, which may differ from this center’s location.</p><button type="button" class="lc-linkbtn" data-act="home-lookup">Choose your city or municipality</button></section>' : '');
      var detailIds = new Set(Array.from(slot.querySelectorAll("[data-detail-id]")).map(function(node) { return node.dataset.detailId; }));
      records.filter(function(record) { return detailIds.has(record.id) || serviceKey(record) === serviceKey(c); }).forEach(function(record) { hydrateDetails(record); });
      if (types.some(function(type) { return typeErrors[type]; })) slot.insertAdjacentHTML("beforeend", '<p>Some published listings could not load. Try again later.</p>');
      root.querySelectorAll(".lc-expanded-context .lc-cardtop").forEach(function(node) { node.remove(); });
      // The reserved context viewport never changes the tile geometry or scroll position.
    }).catch(function() { if (state.selected === c.id) { var slot = el.card.querySelector(".lc-expanded-context"); if (slot) slot.textContent = "Some nearby listings could not load. Close and reopen details to retry."; } });
  }

  var selectionFrame = 0, cardTemplates = new Map();
  function openCard(id, opts) {
    if (!cardModule) {
      var request = ++pendingCard;
      ensureCard().then(function() {
        if (request === pendingCard && state.selected === id) openCard(id, {fromHistory:true});
      }).catch(function() { /* Keep the published actions usable on failure. */ });
    }
    var started = performance.now(), c = BYID[id], opener = document.activeElement;
    if (!c) return false;
    opts = opts || {};
    var retainedExpandFocus = opts.fillOnly ? expandFocus : null;
    if (!opts.fromHistory) writeShowNow();
    closeHomeLookup();
    delete el.card.dataset.lookup;
    window.dispatchEvent(new CustomEvent("lc:search"));
    if (state.results.indexOf(c) < 0) state.results.push(c);
    var replaceTileHistory = !!(history.state && (history.state.lcTile || history.state.lcDrawer));
    if (!state.selected) { lastFocus = document.activeElement; if (!opts.fromHistory) rememberList(); }
    if (detailsExpanded) setExpanded(false, true);
    state.selected = id;
    if (!panelBounds && map && mapReady) panelBounds = map.getBounds();
    if (!document.activeElement || !document.activeElement.closest("#lc-list")) revealRow(id, false);
    if (state.here) c._d = isPrecise(c) && located(c) ? km(state.here, c) : null;
    // Financial assistance layer: stable hospital identity for its opt-in badge.
    el.card.dataset.centerId = c.id;
    var templateKey = JSON.stringify([c.id,c._h,c._d,c._pending,c.source_kind,c.label,c.checked,c.q,c.pr,c.x,c.y,!!cardModule,!!opts.paintFirst,driveOn,allowedTypes().map(function(t) { return state[t]; }),(c._optional || []).map(function(r) { return [r.id,r._pending]; })]);
    var cached = cardTemplates.get(templateKey);
    if (cached) el.card.replaceChildren(cached.content.cloneNode(true));
    else {
    var base = (opts.paintFirst ? immediateCard(c) : cardHtml(c)) + (CFG.driveTime ? '<div class="lc-drive-slot">' + driveTimeNote(c) + '</div>' : '') + (CFG.driveTime ? '<p class="lc-drive-status">Drive-time areas: ' + (driveOn ? 'on' : 'available in Filters') + '. Estimated 30, 60, and 90 minutes by car toward precisely located centers; no ferries. Source: openrouteservice 9.10 on OpenStreetMap (ODbL).</p>' : '');
      el.card.innerHTML = base;
      (opts.paintFirst ? [] : c._optional || []).filter(function(record) { return state[record._type] && (c._type ? state[c._type] : state.hd || c.z); }).forEach(function(record) { el.card.insertAdjacentHTML("beforeend", '<section class="lc-grp">' + optionalCard(record).replace(/<div class="lc-cardtop">.*?<\/div>/, "").replace('id="lc-cn"', '') + '</section>'); });
      // Transport layer: card extension; data is requested only after opt-in.
      // Put asynchronous viewports after all stable content and before provenance.
      el.card.insertAdjacentHTML("beforeend", (faEnabled ? '<div class="lc-fa-slot"></div>' : ''));
      // Trip planning (weather, transport, places to stay) sits above "Near this center" (William, Dec 7 2026); without that slot it goes last.
      var tripHtml = (CFG.places ? '<div class="lc-grp lc-weather-card"></div>' : '') + '<div class="lc-grp lc-transport-card"></div>' + (CFG.places ? '<div class="lc-grp lc-lodging-card"></div>' : '');
      var nearSlot = el.card.querySelector(".lc-expanded-context");
      if (nearSlot) nearSlot.insertAdjacentHTML("beforebegin", tripHtml); else el.card.insertAdjacentHTML("beforeend", tripHtml);
      el.card.insertAdjacentHTML("beforeend", expandedControls());
      var template = document.createElement("template");
      template.innerHTML = el.card.innerHTML;
      if (cardTemplates.size >= 12) cardTemplates.delete(cardTemplates.keys().next().value);
      cardTemplates.set(templateKey, template);
    }
    el.card.hidden = false;
    if (cardModule && !opts.paintFirst) [c].concat(c._optional || []).forEach(function(record) { hydrateDetails(record); });
    measureExpanded();
    if (!opts.fromHistory) window.dispatchEvent(new CustomEvent("lc:details"));
    var selectedRow = rowNodes.get(id), h = selectedRow && selectedRow.querySelector(".lc-open");
    if (h && document.activeElement !== h && !(opener && opener.closest("#lc-list"))) afterInput(function() { idleJob("row-focus", function() { if (h.isConnected && state.selected === id) h.focus({preventScroll:true}); }); });
    el.card.scrollTop = 0;
    function cardHistory() {
      if (state.selected !== id || opts.fromHistory) return;
      var cardUrl = new URL(location.href); cardUrl.searchParams.set("c", id); var url = cardUrl.pathname + cardUrl.search;
      if (replaceTileHistory || (history.state && history.state.lcTile)) history.replaceState({c:id,lcTile:true,lcList:listMemory}, "", url);
      else history.pushState({c:id,lcTile:true,lcList:listMemory}, "", url);
    }
    if (!opts.fromHistory && !replaceTileHistory && !(history.state && history.state.lcTile)) cardHistory();
    else if (!opts.fromHistory) idleJob("card-url", cardHistory);
    idleJob("card-extensions", function() {
      if (state.selected !== id) return;
      window.dispatchEvent(new CustomEvent("rcm:locator-card", { detail: c }));
      cardCallbacks.forEach(function(fn) { fn(c); });
    });
    var slow = (navigator.hardwareConcurrency || 8) <= 4 || performance.now() - started > 16;
    clearTimeout(mapTimer); cancelAnimationFrame(mapFrame);
    cancelAnimationFrame(selectionFrame);
    selectionFrame = requestAnimationFrame(function() {
      if (state.selected !== id) return;
      var padding = map && mapReady && located(c) ? mapPadding() : null;
      if (opts.fillOnly) return;
      refreshMarkers(); paintDriveTime(); highlight(id, true);
      if (map && mapReady && located(c)) {
        var z = Math.min(16, opts.noFly ? map.getZoom() : Math.max(map.getZoom(), isPrecise(c) ? 15 : 13));
        var o = { center: [c.x, c.y], zoom: z, padding: padding };
        if (slow) o.duration = 350;
        if (reduce) map.jumpTo(o); else map.easeTo(o);
      }
    });
    setExpanded(true, true);
    if (retainedExpandFocus) expandFocus = retainedExpandFocus;
    else if (opener && opener.closest("#lc-list")) expandFocus = opener;
    if (opts.paintFirst) afterInput(function() { if (state.selected === id && cardModule) openCard(id, {fromHistory:true, fillOnly:true}); });
    document.title = displayName(c) + " · Find Kidney Care";
    return true;
  }
  function closeCard(fromHistory) {
    ++pendingCard;
    if (!state.selected) return;
    if (!fromHistory && history.state && history.state.lcTile) { if (detailsExpanded) setExpanded(false, true); if (window.lcSyncDrawers) window.lcSyncDrawers(); history.back(); return; }
    if (detailsExpanded) setExpanded(false, true);
    var closedId = state.selected;
    state.selected = null;
    syncSelectedOverlay();
    cancelAnimationFrame(selectionFrame);
    delete el.card.dataset.centerId; // Financial assistance: clear hospital identity.
    el.card.hidden = true; el.card.innerHTML = "";
    el.panel.appendChild(el.card); expandedHeight = 64; renderWindow(true);
    scheduleMap(true);
    selectionFrame = requestAnimationFrame(function() {
      if (state.selected) return;
      var padding = map && mapReady ? mapPadding() : null;
      paintDriveTime(); highlight(null, true);
      if (map && mapReady) map.easeTo({padding:padding,duration:reduce ? 0 : 350});
    });
    document.title = CFG.title;
    if (!fromHistory) { var closeUrl = new URL(location.href); closeUrl.searchParams.delete("c"); history.replaceState({}, "", closeUrl.pathname + closeUrl.search); }
    var back = document.querySelector("#lc-centers.atl-drw:not(.atl-open)") ? document.querySelector(".atl-tab-l") : (lastFocus && document.contains(lastFocus) ? lastFocus : el.listhead);
    if (back) back.focus();
    restoreList();

  }

  function showStack(ids) {
    var items = ids.map(function(id) { return BYID[id]; }).filter(Boolean);
    items.forEach(function(c) { if (state.results.indexOf(c) < 0) state.results.push(c); });
    if (items.length) openCard(items[0].id, {noFly:true});
    announce(items.length + " facilities share this location; choose a tile in Centers.");
  }
  function refreshListViewport() { scrollViewport = listScroll.clientHeight || 400; renderWindow(true); }
  window.addEventListener("lc:centers-open", function() { refreshListViewport(); requestAnimationFrame(refreshListViewport); });
  // ── first-screen search and "Go to the map" (Dec 18 2026 UX review: the map sat 1,800 px down on phones) ──
  function heroFind() {
    var form = document.getElementById("lc-hero-find"), input = document.getElementById("lc-hero-q");
    function toFinder(smooth) { app.scrollIntoView({behavior: smooth && !reduce ? "smooth" : "auto", block: "start"}); }
    if (/^#(finder|map)$/.test(location.hash)) { toFinder(false); setTimeout(function() { if (scrollY < app.offsetTop - 200) toFinder(false); }, 900); }
    document.addEventListener("click", function(e) {
      var a = e.target.closest && e.target.closest('a[href="#finder"]'); if (!a) return;
      e.preventDefault(); toFinder(true); history.replaceState(history.state, "", location.pathname + location.search + "#finder");
    });
    if (!form || !input) return;
    form.addEventListener("submit", function(e) {
      e.preventDefault();
      var text = input.value.trim();
      toFinder(true); openList();
      if (!text) { setTimeout(function() { el.q.focus({preventScroll: true}); }, 350); return; }
      el.q.value = text;
      setTimeout(function() { el.q.focus({preventScroll: true}); el.q.dispatchEvent(new Event("input", {bubbles: true})); }, 350);
    });
  }
  function openList() { window.dispatchEvent(new CustomEvent("lc:search")); refreshListViewport(); }
  function phoneDrawers() {
    el.area.checked = true;
    function syncDrawers() {
      [$("lc-centers"), $("lc-details")].forEach(function(panel) {
        var closed = panel.classList.contains("atl-drw") && !panel.classList.contains("atl-open");
        var hide = closed || !!$("lc-expanded-dialog"), ae = document.activeElement;
        if (hide && ae && ae !== document.body && panel.contains(ae)) { var dlg = $("lc-expanded-dialog"); if (dlg && dlg.contains(ae)) {} else if (typeof ae.blur === "function") ae.blur(); }
        panel.inert = hide;
        panel.setAttribute("aria-hidden", String(closed || !!$("lc-expanded-dialog")));
      });
    }
    window.lcSyncDrawers = syncDrawers;
    [$("lc-centers"), $("lc-details")].forEach(function(panel) { new MutationObserver(syncDrawers).observe(panel, {attributes:true,attributeFilter:["class"]}); });
    syncDrawers();

  }
  // ── map (MapLibre GL JS, loaded after first paint) ───────────────────────────────────────────────────────
  function isDark() { return /(^|\s)dark(\s|$)/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function styleUrl() { return isDark() ? BASEMAP.dark : BASEMAP.light; }
  function mapPadding() {
    var wrap = document.querySelector(".lc-mapwrap").getBoundingClientRect(), panel = $("lc-expanded-dialog");
    if (app.classList.contains("lc-portrait-tablet")) panel = panel || app.querySelector(".atl-drw.atl-open");
    var covered = panel && (app.classList.contains("lc-portrait-tablet") || !phoneMq.matches) ? Math.max(0, panel.getBoundingClientRect().right - wrap.left) : 0;
    return {top:24,bottom:40,left:Math.min(covered + 24, Math.max(24, wrap.width - 120)),right:24};
  }
  function loadScript(src) {
    return new Promise(function (ok, fail) {
      var s = document.createElement("script"); s.src = src; s.async = true;
      s.onload = ok; s.onerror = fail; document.head.appendChild(s);
    });
  }
  function loadCss(href) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = href; document.head.appendChild(l);
  }
  function mapMessage(t) {
    el.mapmsg.textContent = t || "";
    el.mapmsg.hidden = !t;
  }
  function startMap() {
    if (mapLoading) return;
    mapLoading = true;
    if (navigator.onLine === false) { mapMessage("Map needs a connection. The list still works."); mapLoading = false; return; }
    loadCss(CFG.maplibreCss);
    var p = loadScript(CFG.maplibre);
    if (BASEMAP.pmtiles) p = p.then(function () { return loadScript(CFG.pmtilesJs); });
    p.then(initMap, function () { mapLoading = false; mapMessage("Map needs a connection. The list still works."); });
  }

  var markerOn = {hd:true, kt:true, pd:true};
  function markerVisible(c) { return located(c); }
  function markerType(c) { return markerRoles(c)[0]; }
  // One facility, several roles: the pin shows the role of a selected filter, hospital first, then dialysis, then
  // programs (William, Dec 20 2026: Hospital, then HD, then YAKAP, then GAMOT as filters change). The selected pin
  // shows the next role at each half turn (syncSelectedOverlay).
  function markerRoles(c) {
    if (c._type === "assist-local") return [c._sub];
    if (state.hd && isHdInquiry(c)) return ["hospitals"];
    var active = services(c).filter(function(t) { return state[t]; });
    if (state["assist-local"] && c._malasakit && faSub.malasakit) active.push("malasakit");
    var roles = PIN_ORDER.filter(function(t) { return active.indexOf(t) >= 0; });
    active.forEach(function(t) { if (roles.indexOf(t) < 0) roles.push(t); });
    return roles.length ? roles : [c.z ? hasKT(c) ? "kt" : "pd" : "hd"];
  }
  var PIN_ORDER = ["hospitals","hd","kt","pd","malasakit","yakap","gamot","tbdots","cancer","abtc","hiv","asc","laboratories","blood","ambulance"];
  function geojson() {
    return {type:"FeatureCollection",features:(state.mapResults || state.results).filter(function(c) { return c.id !== state.selected && located(c); }).map(function(c) {
      var type = markerType(c), symbol = true;
      return {type:"Feature",geometry:{type:"Point",coordinates:[c.x,c.y]},properties:{id:c.id,markerType:type,g:c.g || "P",z:symbol ? 1 : 0,
        icon:symbol ? "z-" + spriteType(c) + (isPrecise(c) ? "" : "-a") : "",kt:type === "kt" ? 1 : 0,ex:isPrecise(c) ? 1 : 0}};
    })};
  }
  function zgeojson() { return {type:"FeatureCollection",features:[]}; }
  // Approved v3: original teardrops and monochrome glyphs; no external artwork requests.
  var markerColors = {"hd":"#009C9A","hd-public":"#398B39","pd":"#299FE5","kt":"#9E32A8","yakap":"#E0AC00","gamot":"#23CED1","tbdots":"#E13243","hospitals":"#0864B8","laboratories":"#59616B","blood":"#AE1551","ambulance":"#E38A00","dswd":"#4434BA","pcso":"#ED5B16","malasakit":"#ED3994","cswdo":"#774722","mayor":"#79AB79","congressional":"#7660E4","assist-local":"#774722","abtc":"#6B7F14","hiv":"#5146A8","asc":"#1E6A84","cancer":"#B23A6E"};
  var markerArtwork = {"hd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-p\" style=\"color:white\"><defs><linearGradient id=\"hd-private\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#009C9A\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hd-private)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#003837\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"15\" r=\".7\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"11\" cy=\"15\" r=\".7\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-p\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\"/></g></svg>\n","outline":"#003837"},"hd-public":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-g\" style=\"color:white\"><defs><linearGradient id=\"hd-government\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#398B39\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hd-government)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#153215\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"15\" r=\".7\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"11\" cy=\"15\" r=\".7\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-g\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\"/></g></svg>\n","outline":"#153215"},"pd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"bag\" style=\"color:white\"><defs><linearGradient id=\"pd\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#299FE5\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#pd)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#0F3952\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\" stroke=\"#0F3952\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\" stroke=\"#0F3952\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"#0F3952\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\"/><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\"/><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"bag\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\"/><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\"/><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#0F3952"},"kt":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"kidney\" style=\"color:white\"><defs><linearGradient id=\"transplant\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#9E32A8\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#transplant)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#39123C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"#39123C\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M14 12q6 1 4 9\" stroke=\"#39123C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M14 12q6 1 4 9\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"kidney\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M14 12q6 1 4 9\"/></g></svg>\n","outline":"#39123C"},"yakap":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"house-cross\" style=\"color:white\"><defs><linearGradient id=\"yakap\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E0AC00\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#yakap)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#513E00\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\" stroke=\"#513E00\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"5.6\" stroke=\"#513E00\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\"/><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"house-cross\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\"/><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></svg>\n","outline":"#513E00"},"gamot":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"capsule\" style=\"color:white\"><defs><linearGradient id=\"gamot\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#23CED1\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#gamot)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#0D4A4B\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\" stroke=\"#0D4A4B\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\" stroke=\"#0D4A4B\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\"/><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\"/></g></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"capsule\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\"/><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\"/></g></g></svg>\n","outline":"#0D4A4B"},"tbdots":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"lungs\" style=\"color:white\"><defs><linearGradient id=\"tbdots\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E13243\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#tbdots)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#511218\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\" stroke=\"#511218\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"#511218\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\"/><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"lungs\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\"/><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#511218"},"hospitals":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"cross\" style=\"color:white\"><defs><linearGradient id=\"hospital\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#0864B8\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hospital)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#032442\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"#032442\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"cross\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#032442"},"laboratories":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"flask\" style=\"color:white\"><defs><linearGradient id=\"laboratory\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#59616B\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#laboratory)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#202327\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\" stroke=\"#202327\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\" stroke=\"#202327\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\"/><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"flask\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\"/><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\"/></g></svg>\n","outline":"#202327"},"blood":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"drop\" style=\"color:white\"><defs><linearGradient id=\"blood\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#AE1551\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#blood)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#3F081D\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"#3F081D\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M8 16q0 3 3 3\" stroke=\"#3F081D\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M8 16q0 3 3 3\" stroke=\"#AE1551\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"drop\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M8 16q0 3 3 3\" stroke=\"#ffffff\"/></g></svg>\n","outline":"#3F081D"},"ambulance":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ambulance\" style=\"color:white\"><defs><linearGradient id=\"ambulance\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E38A00\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#ambulance)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#523200\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"18\" r=\"2.5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"17\" cy=\"18\" r=\"2.5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\"/><circle cx=\"7\" cy=\"18\" r=\"2.5\"/><circle cx=\"17\" cy=\"18\" r=\"2.5\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ambulance\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\"/><circle cx=\"7\" cy=\"18\" r=\"2.5\"/><circle cx=\"17\" cy=\"18\" r=\"2.5\"/></g></svg>\n","outline":"#523200"},"dswd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"people\" style=\"color:white\"><defs><linearGradient id=\"dswd\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#4434BA\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#dswd)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#181343\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\"/><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"people\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\"/><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\"/></g></svg>\n","outline":"#181343"},"pcso":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-rays\" style=\"color:white\"><defs><linearGradient id=\"pcso\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#ED5B16\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#pcso)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#552108\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\" stroke=\"#552108\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-rays\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\"/></g></svg>\n","outline":"#552108"},"malasakit":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hands-heart\" style=\"color:white\"><defs><linearGradient id=\"malasakit\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#ED3994\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#malasakit)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#551535\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"#551535\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\" stroke=\"#551535\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hands-heart\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\"/></g></svg>\n","outline":"#551535"},"cswdo":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:white\"><defs><linearGradient id=\"cswdo\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#774722\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#cswdo)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2B1A0C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></svg>\n","outline":"#2B1A0C"},"mayor":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"city-hall\" style=\"color:white\"><defs><linearGradient id=\"mayor\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#79AB79\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#mayor)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2C3E2C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\" stroke=\"#2C3E2C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"city-hall\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\"/></g></svg>\n","outline":"#2C3E2C"},"congressional":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"document-pin\" style=\"color:white\"><defs><linearGradient id=\"district\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#7660E4\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#district)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2A2352\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\"/><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\"/><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"document-pin\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\"/><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\"/><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\"/></g></svg>\n","outline":"#2A2352"},"assist-local":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-heart\" style=\"color:white\"><defs><linearGradient id=\"assist-local\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#774722\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#assist-local)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2B1A0C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M3.2 14.4c1.8-1.3 4-1.7 6-1.2l3.3.9c.9.3 1.2 1.3.5 1.9-.4.4-1.1.5-1.7.3l-2.4-.6\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M3.6 19c2.9 1.4 6.7 1.3 9.4-.3l6.6-4.2c.7-.5.9-1.5.3-2.1-.5-.5-1.2-.5-1.8-.2l-3.3 2\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M12 10.4S8.7 8.4 8.7 6.1a1.9 1.9 0 0 1 3.3-1.1 1.9 1.9 0 0 1 3.3 1.1c0 2.3-3.3 4.3-3.3 4.3Z\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M3.2 14.4c1.8-1.3 4-1.7 6-1.2l3.3.9c.9.3 1.2 1.3.5 1.9-.4.4-1.1.5-1.7.3l-2.4-.6\"/><path d=\"M3.6 19c2.9 1.4 6.7 1.3 9.4-.3l6.6-4.2c.7-.5.9-1.5.3-2.1-.5-.5-1.2-.5-1.8-.2l-3.3 2\"/><path d=\"M12 10.4S8.7 8.4 8.7 6.1a1.9 1.9 0 0 1 3.3-1.1 1.9 1.9 0 0 1 3.3 1.1c0 2.3-3.3 4.3-3.3 4.3Z\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-heart\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M3.2 14.4c1.8-1.3 4-1.7 6-1.2l3.3.9c.9.3 1.2 1.3.5 1.9-.4.4-1.1.5-1.7.3l-2.4-.6\"/><path d=\"M3.6 19c2.9 1.4 6.7 1.3 9.4-.3l6.6-4.2c.7-.5.9-1.5.3-2.1-.5-.5-1.2-.5-1.8-.2l-3.3 2\"/><path d=\"M12 10.4S8.7 8.4 8.7 6.1a1.9 1.9 0 0 1 3.3-1.1 1.9 1.9 0 0 1 3.3 1.1c0 2.3-3.3 4.3-3.3 4.3Z\"/></g></svg>\n","outline":"#2B1A0C"}};
  Object.assign(markerArtwork, {"abtc":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"paw\" style=\"color:white\"><defs><linearGradient id=\"abtc\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#6B7F14\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#abtc)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#252C07\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"5\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"#252C07\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><circle cx=\"9.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"#252C07\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><circle cx=\"14.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"#252C07\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><circle cx=\"19\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"#252C07\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M12 11c-3 0-6.5 4.5-6.5 7.5A2.6 2.6 0 0 0 8.2 21c1.4 0 2.4-.9 3.8-.9s2.4.9 3.8.9a2.6 2.6 0 0 0 2.7-2.5c0-3-3.5-7.5-6.5-7.5Z\" fill=\"currentColor\" stroke=\"#252C07\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"5\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"9.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"14.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"19\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M12 11c-3 0-6.5 4.5-6.5 7.5A2.6 2.6 0 0 0 8.2 21c1.4 0 2.4-.9 3.8-.9s2.4.9 3.8.9a2.6 2.6 0 0 0 2.7-2.5c0-3-3.5-7.5-6.5-7.5Z\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"paw\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"5\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"9.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"14.5\" cy=\"5\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><circle cx=\"19\" cy=\"10\" r=\"2.2\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M12 11c-3 0-6.5 4.5-6.5 7.5A2.6 2.6 0 0 0 8.2 21c1.4 0 2.4-.9 3.8-.9s2.4.9 3.8.9a2.6 2.6 0 0 0 2.7-2.5c0-3-3.5-7.5-6.5-7.5Z\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#252C07"},"hiv":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"shield-plus\" style=\"color:white\"><defs><linearGradient id=\"hiv\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#5146A8\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hiv)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#1C183B\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2 4 5v6c0 5 3.4 9 8 11 4.6-2 8-6 8-11V5Z\" stroke-width=\"4.3\" stroke=\"#1C183B\" paint-order=\"stroke fill\" /><path d=\"M12 8v7m-3.5-3.5h7\" stroke-width=\"5.6\" stroke=\"#1C183B\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2 4 5v6c0 5 3.4 9 8 11 4.6-2 8-6 8-11V5Z\"/><path d=\"M12 8v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"shield-plus\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2 4 5v6c0 5 3.4 9 8 11 4.6-2 8-6 8-11V5Z\"/><path d=\"M12 8v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></svg>\n","outline":"#1C183B"},"asc":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"scalpel\" style=\"color:white\"><defs><linearGradient id=\"asc\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#1E6A84\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#asc)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#0A252E\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M21 3 10 14l2.5 2.5L22.5 6c.6-1.4-.1-2.6-1.5-3Z\" fill=\"currentColor\" stroke=\"#0A252E\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M10 14 3 21m4.5-1.5L12.5 16\" stroke-width=\"4.3\" stroke=\"#0A252E\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M21 3 10 14l2.5 2.5L22.5 6c.6-1.4-.1-2.6-1.5-3Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 14 3 21m4.5-1.5L12.5 16\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"scalpel\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M21 3 10 14l2.5 2.5L22.5 6c.6-1.4-.1-2.6-1.5-3Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 14 3 21m4.5-1.5L12.5 16\"/></g></svg>\n","outline":"#0A252E"}});
  Object.assign(markerArtwork, {"cancer":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ribbon\" style=\"color:white\"><defs><linearGradient id=\"cancer\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#B23A6E\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#cancer)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#3D1226\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3c-2 0-3.5 1.5-3.5 3.6 0 2 1.4 4 3.5 6.4 2.1-2.4 3.5-4.4 3.5-6.4C15.5 4.5 14 3 12 3Z\" stroke-width=\"4.3\" stroke=\"#3D1226\" paint-order=\"stroke fill\" /><path d=\"M10.2 11 6 20.5l3-.8 1.6 2.3 2.6-6.3M13.8 11 18 20.5l-3-.8-1.6 2.3-2.4-5.8\" stroke-width=\"4.3\" stroke=\"#3D1226\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3c-2 0-3.5 1.5-3.5 3.6 0 2 1.4 4 3.5 6.4 2.1-2.4 3.5-4.4 3.5-6.4C15.5 4.5 14 3 12 3Z\"/><path d=\"M10.2 11 6 20.5l3-.8 1.6 2.3 2.6-6.3M13.8 11 18 20.5l-3-.8-1.6 2.3-2.4-5.8\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ribbon\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3c-2 0-3.5 1.5-3.5 3.6 0 2 1.4 4 3.5 6.4 2.1-2.4 3.5-4.4 3.5-6.4C15.5 4.5 14 3 12 3Z\"/><path d=\"M10.2 11 6 20.5l3-.8 1.6 2.3 2.6-6.3M13.8 11 18 20.5l-3-.8-1.6 2.3-2.4-5.8\"/></g></svg>\n","outline":"#3D1226"}});
  function markerSvg(type, hollow) {
    var epaper = document.documentElement.getAttribute("data-shade") === "epaper";
    var art = markerArtwork[type] || markerArtwork.hd;
    var svg = epaper ? art.glyph : art.pin;
    return svg.replace('<svg ', '<svg class="lc-marker-icon" data-marker-type="' + type + '" ').replace(/aria-label="[^"]*"/, 'aria-label="' + esc(TYPE_NAMES[type] || FA_NAMES[type] || TYPE_NAMES.hd) + '"');
  }
  function spriteType(c) {
    var type = markerType(c);
    var types = /^(yakap|gamot|tbdots)$/.test(type) ? services(c).filter(function(t) { return state[t] && /^(yakap|gamot|tbdots)$/.test(t); }).sort() : [];
    return types.length > 1 ? "multi-" + types.join("-") : type === "hd" && c.g === "G" ? "hd-public" : type;
  }
  function spriteSvg(type, hollow) {
    var types = type.indexOf("multi-") === 0 ? type.slice(6).split("-") : [type];
    var epaper = document.documentElement.getAttribute("data-shade") === "epaper";
    var art = markerArtwork[types[0]] || markerArtwork.hd;
    // 48px transparent hit box, 32px pin, rasterized at DPR 3. The tip is (24,48).
    var pin = epaper ? '<svg x="8" y="16" width="32" height="32" viewBox="0 0 24 24"><path d="M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z" fill="white" stroke="black" stroke-width=".7"/>' + art.glyph.replace(/<svg[^>]*>/,'<svg x="4.3" y="2.1" width="15.36" height="15.36" viewBox="0 0 24 24">') + '</svg>' : art.pin.replace('<svg ', '<svg x="8" y="16" ').replace('width="24" height="24"','width="32" height="32"');
    var badges = types.length < 2 ? '' : types.slice(1).map(function(t,i) { return markerSvg(t).replace('<svg ', '<svg x="' + (27+i*10) + '" y="12" ').replace('width="24" height="24"','width="12" height="12"'); }).join('');
    return '<svg class="lc-marker-icon" xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 48 48">' + pin + badges + '</svg>';
  }
  function spriteTypes(activeOnly) {
    var types = Object.keys(markerColors).concat(["multi-gamot-yakap","multi-tbdots-yakap","multi-gamot-tbdots","multi-gamot-tbdots-yakap"]);
    return !activeOnly ? types : types.filter(function(t) {
      if (t === "hospitals" && state.hd) return true;
      if (t.indexOf("multi-") === 0) return t.slice(6).split("-").every(function(k) { return state[k]; });
      return !!state[t === "hd-public" ? "hd" : /^(dswd|pcso|malasakit|cswdo|mayor|congressional)$/.test(t) ? "assist-local" : t];
    });
  }
  var iconLoad = null;
  function addIcons() {
    if (iconLoad) return iconLoad;
    var iconShade = document.documentElement.getAttribute("data-shade");
    iconLoad = Promise.all(spriteTypes(true).flatMap(function(type) {
      return [false,true].map(function(hollow) {
        var name = "z-" + type + (hollow ? "-a" : "");
        if (map.hasImage(name)) return Promise.resolve();
        return new Promise(function(resolve,reject) {
          var image = new Image(); image.onload = function() {
            if (iconShade !== document.documentElement.getAttribute("data-shade")) { resolve(); return; }
            if (!map.hasImage(name)) map.addImage(name, image, {pixelRatio:2}); resolve();
          }; image.onerror = reject;
          image.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(spriteSvg(type,hollow));
        });
      });
    })).finally(function() { iconLoad = null; });
    return iconLoad;
  }

  function clusterColor() {
    if (document.documentElement.getAttribute("data-shade") === "epaper") return "#111111";
    var color = ["case"];
    Object.keys(markerColors).forEach(function(type) {
      color.push(["==", ["coalesce", ["get", type], 0], ["get", "point_count"]], markerColors[type]);
    });
    color.push(COLORS.cluster); // Mixed active services share a neutral cluster.
    return color;
  }

  function addLayers() {
    if (!spriteTypes(true).every(function(t) { return map.hasImage("z-" + t) && map.hasImage("z-" + t + "-a"); })) { addIcons().then(addLayers).catch(function() { mapMessage("Map symbols could not load. The Centers list still works."); }); return; }
    if (!map.getSource("clinics")) {
      var clusterProperties = {};
      Object.keys(markerColors).forEach(function(type) { clusterProperties[type] = ["+", ["case", ["==", ["get", "markerType"], type], 1, 0]]; });
      map.addSource("clinics", { type: "geojson", data: geojson(), clusterProperties: clusterProperties, cluster: true, clusterMaxZoom: 12, clusterRadius: 68, maxzoom: 23 });
    }
    if (!map.getSource("zfac")) map.addSource("zfac", { type: "geojson", data: zgeojson() });
    if (!map.getSource("sel")) map.addSource("sel", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    if (!map.getSource("sel-outline")) map.addSource("sel-outline", {type:"geojson",data:{type:"FeatureCollection",features:[]}});
    if (!map.getSource("me")) map.addSource("me", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    var dark = isDark(), ring = dark ? "#0f1520" : "#ffffff", font = [BASEMAP.font];
    var add = function (l) { if (!map.getLayer(l.id)) map.addLayer(l); };
    add({ id: "sel-area", type: "circle", source: "sel", filter: ["==", ["get", "kind"], "area"],
      paint: { "circle-color": COLORS.sel, "circle-opacity": 0.08, "circle-stroke-color": COLORS.sel, "circle-stroke-width": 1,
        "circle-stroke-opacity": 0, "circle-radius": ["coalesce", ["get", "r0"], 0] } });
    add({id:"sel-area-outline",type:"line",source:"sel-outline",paint:{"line-color":COLORS.sel,"line-opacity":0.5,"line-width":1,"line-dasharray":[3,3]}});
    add({ id: "cluster-shadow", type: "circle", source: "clinics", filter: ["has", "point_count"],
      paint: {"circle-color":COLORS.cluster,"circle-opacity":0.18,"circle-radius":["step",["get","point_count"],24,50,26,150,31],"circle-translate":[0,3],"circle-blur":0.3} });
    add({ id: "clusters", type: "circle", source: "clinics", filter: ["has", "point_count"],
      paint: { "circle-color": clusterColor(), "circle-opacity": 0.65, "circle-stroke-opacity": 1, "circle-stroke-color": clusterColor(), "circle-stroke-width": 2,
        "circle-radius": ["step", ["get", "point_count"], 22, 50, 24, 150, 29] } });
    add({id:"cluster-highlight",type:"circle",source:"clinics",filter:["has","point_count"],paint:{"circle-color":"#ffffff","circle-opacity":0.10,"circle-radius":["step",["get","point_count"],15,50,17,150,21],"circle-translate":[0,-4],"circle-blur":0.5}});
    add({ id: "cluster-count", type: "symbol", source: "clinics", filter: ["has", "point_count"],
      layout: { "text-field": ["get", "point_count_abbreviated"], "text-font": font, "text-size": 13, "text-allow-overlap": true },
      paint: { "text-color": "#ffffff", "text-halo-color": "#1F3864", "text-halo-width": 2 } });
    // Light disc behind each pin, shown only while a shaded map layer is on, so pins stay visible over it.
    add({ id: "pts-halo", type: "circle", source: "clinics", filter: ["!", ["has", "point_count"]], layout: { visibility: "none" },
      paint: { "circle-radius": 19, "circle-translate": [0, -21], "circle-color": ring, "circle-opacity": 0.92,
        "circle-stroke-color": dark ? "#e8eef5" : "#1F3864", "circle-stroke-width": 1.5, "circle-stroke-opacity": 0.35 } });
    add({ id: "pts", type: "symbol", source: "clinics", filter: ["!", ["has", "point_count"]],
      layout: { "icon-image": ["get", "icon"], "icon-allow-overlap": true, "icon-ignore-placement": true,
        "icon-anchor": "bottom", "icon-size": 1 } });
    add({ id: "selected-dot", type: "circle", source: "sel", filter: ["==", ["get", "selected"], true],
      paint: { "circle-radius": 7, "circle-color": ["get", "color"], "circle-stroke-color": "#ffffff", "circle-stroke-width": 2 } });
    add({ id: "sel-pt", type: "circle", source: "sel", filter: ["==", ["get", "kind"], "pt"],
      paint: { "circle-radius": 22, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": COLORS.sel, "circle-stroke-width": 4 } });
    add({ id: "me", type: "circle", source: "me",
      paint: { "circle-radius": 8, "circle-color": "#2563eb", "circle-stroke-color": "#ffffff", "circle-stroke-width": 3 } });
    addOverlays();
    topLayers();
    overlayContrast(true);
    highlight(state.selected || hoverId, false);
    if (state.here) setMe(state.here);
  }

  // Map layers (shaded regions, hazard zones, drive time) sit under the basemap's roads and place names,
  // and every marker sits above them. Overlay modules ask for their insertion point here.
  var OVERLAY_ID = /^(nf-|pop-|hz-|drive-|bd-|sat$|kc-3d$)/;
  var MARKER_IDS = ["sel-area", "sel-area-outline", "lm-clusters", "fa-clusters", "cluster-shadow", "clusters", "pts-halo", "pts"];
  function overlayBefore(kind) {
    var layers = (map && map.getStyle() && map.getStyle().layers) || [];
    if (kind === "marker") {
      for (var m = 0; m < layers.length; m++) if (MARKER_IDS.indexOf(layers[m].id) >= 0) return layers[m].id;
      return undefined;
    }
    for (var i = 0; i < layers.length; i++) {
      var l = layers[i];
      if (OVERLAY_ID.test(l.id) || MARKER_IDS.indexOf(l.id) >= 0) continue;
      if (kind === "line" ? l.type === "symbol" : (l.type === "symbol" || /^(roads?|transportation|tunnel|bridge|highway)/i.test(l.id))) return l.id;
    }
    return overlayBefore("marker");
  }
  var shadedOn = null;
  function overlayContrast(force) {
    if (!map || !map.getLayer("pts-halo")) return;
    var on = ["nf-fill", "pop-fill", "hz-fill", "hz-fill-2", "drive-90", "drive-60", "drive-30"].some(function (id) { return !!map.getLayer(id); });
    if (!force && on === shadedOn) return;
    shadedOn = on;
    map.setLayoutProperty("pts-halo", "visibility", on ? "visible" : "none");
    var epaper = document.documentElement.getAttribute("data-shade") === "epaper";
    map.setPaintProperty("clusters", "circle-opacity", on ? 0.92 : 0.65);
    map.setPaintProperty("clusters", "circle-stroke-color", on && !epaper ? (isDark() ? "#e8eef5" : "#ffffff") : clusterColor());
    labelContrast(on && !epaper);
  }
  /* Basemap place names get a wider, solid outline and full-strength text while a shaded layer is on (Dec 14 2026, Dr. Rivero:
     "barely visible labels"). The basemap's own values are kept and put back when the layer goes off. */
  var labelSaved = {};
  function labelContrast(on) {
    var layers = (map.getStyle() && map.getStyle().layers) || [], dark = isDark();
    layers.forEach(function (l) {
      if (l.type !== "symbol" || OVERLAY_ID.test(l.id) || /^(lm-|fa-|sel|me$|cluster|pts|selected)/.test(l.id)) return;
      if (!l.layout || !l.layout["text-field"]) return;
      if (on) {
        if (!labelSaved[l.id]) labelSaved[l.id] = {c: map.getPaintProperty(l.id, "text-color"), h: map.getPaintProperty(l.id, "text-halo-color"),
          w: map.getPaintProperty(l.id, "text-halo-width"), b: map.getPaintProperty(l.id, "text-halo-blur")};
        map.setPaintProperty(l.id, "text-color", dark ? "#ffffff" : "#0b1526");
        map.setPaintProperty(l.id, "text-halo-color", dark ? "rgba(6,10,18,0.95)" : "rgba(255,255,255,0.96)");
        map.setPaintProperty(l.id, "text-halo-width", 2.2);
        map.setPaintProperty(l.id, "text-halo-blur", 0.3);
      } else if (labelSaved[l.id]) {
        var o = labelSaved[l.id];
        map.setPaintProperty(l.id, "text-color", o.c); map.setPaintProperty(l.id, "text-halo-color", o.h);
        map.setPaintProperty(l.id, "text-halo-width", o.w); map.setPaintProperty(l.id, "text-halo-blur", o.b);
      }
    });
    if (!on) labelSaved = {};
  }
  function topLayers() {
    ["sel-area", "sel-area-outline", "selected-dot", "sel-pt", "me"].forEach(function (id) { if (map.getLayer(id)) map.moveLayer(id); });
  }
  var mapTimer = 0, mapFrame = 0, sourceCache = {};
  function scheduleMap(keepMap) {
    clearTimeout(mapTimer); cancelAnimationFrame(mapFrame);
    mapTimer = setTimeout(function() { mapFrame = requestAnimationFrame(function() {
      if (mapMoving) { queueMapWrite("refresh", function() { if (keepMap) refreshMarkers(); else syncMap(); }); return; }
      if (keepMap) refreshMarkers(); else syncMap();
    }); }, 50);
  }
  var mapWrites = new Map(), mapWriteFrame = 0;
  function queueMapWrite(key, fn) {
    mapWrites.set(key, fn);
    if (mapMoving || mapWriteFrame) return;
    mapWriteFrame = requestAnimationFrame(function() {
      mapWriteFrame = 0;
      if (mapMoving) return;
      var batch = Array.from(mapWrites.values()); mapWrites.clear();
      batch.forEach(function(write) { write(); });
    });
  }
  function setSource(id, data) {
    queueMapWrite("source:" + id, function() { applySource(id, data); });
  }
  function applySource(id, data) {
    var source = map && mapReady && map.getSource(id); if (!source) return;
    var signature = JSON.stringify(data);
    if (sourceCache[id] && sourceCache[id].source === source && sourceCache[id].signature === signature) return;
    sourceCache[id] = {source:source,signature:signature}; stats.setData++; source.setData(data);
  }
  function refreshMarkers() { if (map && mapReady) addIcons().catch(function() { mapMessage("Map symbols could not load. The Centers list still works."); }); setSource("clinics", geojson()); }

  var overlayCredits = [], overlayKeys = [], overlayCallbacks = [], attrib = null, attribFrame = null, attribText = null;
  function setOverlayCredit(key, html) {
    var i = overlayKeys.indexOf(key);
    if (i >= 0) { overlayKeys.splice(i, 1); overlayCredits.splice(i, 1); }
    if (html != null) { overlayKeys.push(key); overlayCredits.push(html); }
    setAttribution();
  }
  function setAttribution() {
    if (!map || attribFrame !== null) return;
    // MapLibre snapshots event listeners: removing a control during dispatch leaves
    // its queued data handler with no _map. Rebuild only after dispatch completes.
    attribFrame = window.requestAnimationFrame(function () {
      attribFrame = null;
      var sources = (map.getStyle() || {}).sources || {};
      var supplied = Object.keys(sources).some(function (key) { var source = map.getSource(key);
        return /openstreetmap/i.test((source && source.attribution) || sources[key].attribution || ""); });
      var sourceCredits = Object.keys(sources).map(function (key) {
        var source = map.getSource(key);
        return (source && source.attribution) || sources[key].attribution || "";
      }).filter(Boolean);
      var osmSeen = false;
      var credits = [CFG.attribution].concat(supplied ? [] : [BASEMAP.credit], sourceCredits, overlayCredits).map(function (credit) {
        return credit.replace(/(?:©\s*)?<a\b[^>]*href=["'][^"']*openstreetmap\.org[^"']*["'][^>]*>.*?<\/a>(?:\s*\(ODbL\))?/gi, function (link) {
          if (osmSeen) return "";
          osmSeen = true; return '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap contributors</a> (ODbL)';
        }).replace(/^[\s·|]+|[\s·|]+$/g, "");
      }).filter(function (credit, i, all) { return credit && all.indexOf(credit) === i; });
      var text = JSON.stringify(credits);
      if (attrib && text === attribText) return;
      var existing = !!attrib;
      if (!attrib) attrib = new window.maplibregl.AttributionControl({ compact: true, customAttribution: credits });
      // Custom list includes source credits; prevent MapLibre from adding them twice.
      attrib._updateAttributions = function () {
        if (this._innerContainer) this._innerContainer.innerHTML = credits.join(" | ");
      };
      if (existing) attrib._updateAttributions();
      else {
        map.addControl(attrib, "bottom-right");
        // MapLibre 5.24 starts compact controls expanded. Minimize synchronously
        // before paint so late source metadata cannot replace the hero as LCP.
        if (window.matchMedia("(max-width:1180px), (pointer:coarse)").matches) {
          attrib._container.classList.remove("maplibregl-compact-show");
          attrib._container.removeAttribute("open");
        }
      }
      attribText = text;
    });
  }

  function addOverlays() {
    // Overlay fill layers must use beforeId "clusters" so markers stay on top.
    overlayCallbacks.forEach(function (fn) { fn(map); });
  }
  window.RCMLocator = { overlayBefore: overlayBefore, isServiceSelected: function(type) { return allowedTypes().indexOf(type) >= 0 && !!state[type]; }, financialAssistance: CFG.financialAssistance === true, map: function () { return map; }, setOverlayCredit: setOverlayCredit,
    // The hero uses the same filtered results; it never moves the main map automatically.
    tourFacilities: function() { return state.results.filter(function(c) { return located(c) && !c._pending; }).map(function(c) {
      return {id:c.id, name:displayName(c), x:c.x, y:c.y, precise:isPrecise(c), location:[c.m,c.p].filter(Boolean).join(", "), service:services(c).map(function(t) { return TYPE_NAMES[t] || t; }).join(" · ")};
    }); },
    tourServices: function() { return allowedTypes().map(function(t) { return {id:t, name:TYPE_NAMES[t], selected:!!state[t]}; }); },
    selectTourService: function(type) { if (allowedTypes().indexOf(type) >= 0) setTypes([type], true); },
    openFeaturedFacility: async function(stop) {
      await loadType(stop.kind, {lng:stop.x,lat:stop.y});
      if(stop.kind === "assist-local") await loadNational();
      await loadNeededRegions(stop.kind, {lng:stop.x,lat:stop.y});
      var c = BYID[stop.id] || EVERY.find(function(row) { return row.id === stop.id || (services(row).indexOf(stop.kind)>=0 && Math.abs(row.x-stop.x)<.03 && Math.abs(row.y-stop.y)<.03 && (fold(row.n)===fold(stop.name) || fold(stop.name).indexOf(fold(row.n))===0)); });
      if (!c) throw new Error("Facility listing unavailable");
      state[stop.kind]=true; writeShow(); update(); openCard(c.id);
      window.dispatchEvent(new CustomEvent("lc:details")); app.scrollIntoView({behavior:reduce ? "auto" : "smooth",block:"start"});
    },
    openTourFacility: function(id) { if (!state.results.some(function(c) { return c.id === id; })) return; openCard(id); window.dispatchEvent(new CustomEvent("lc:details")); app.scrollIntoView({behavior:reduce ? "auto" : "smooth", block:"start"}); },
    // Hospital context extension; independent of map availability.
    onCard: function (fn) { cardCallbacks.push(fn); if (state.selected && BYID[state.selected]) fn(BYID[state.selected]); },
    onLayers: function (fn) { overlayCallbacks.push(fn); if (map && mapReady) { fn(map); topLayers(); } },
    // Place search (locator-places.js): list centers by distance from a chosen street or landmark, like Near me.
    nearPlace: function (p) {
      if (state.selected) closeCard();
      state.q = ""; normalizedQuery = null; state.here = {x:p.x, y:p.y}; state.hereLabel = p.label; state.nearMode = true;
      el.q.value = p.label; syncSearchClear(); el.near.setAttribute("aria-pressed", "false"); setMe(null); update();
    } };

  var populationModule = window.RCMLocatorPopulation ? window.RCMLocatorPopulation(populationContext) : null, populationLoading = null;
  function populationContext() { return {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG}; }
  function ensurePopulation() {
    if (populationModule) return Promise.resolve();
    if (!populationLoading) populationLoading = loadScript(CFG.populationScript).then(function() { populationModule = window.RCMLocatorPopulation(populationContext); }).catch(function(error) { populationLoading = null; throw error; });
    return populationLoading;
  }

  var driveModule = window.RCMLocatorDrive ? window.RCMLocatorDrive(driveContext) : null, driveLoading = null;
  function driveContext() { return {$, map, state, setLayerFilter, isDark, driveOn, CFG}; }
  function ensureDrive() {
    if (driveModule) return Promise.resolve();
    if (!driveLoading) driveLoading = loadScript(CFG.driveScript).then(function() { driveModule = window.RCMLocatorDrive(driveContext); }).catch(function(error) { driveLoading = null; throw error; });
    return driveLoading;
  }

  // Drive-time archive is registered only on opt-in, using the shared PMTiles protocol.
  var driveOn = false;
  var filterCache = {};
  function setLayerFilter(id, filter) {
    queueMapWrite("filter:" + id, function() { applyLayerFilter(id, filter); });
  }
  function applyLayerFilter(id, filter) {
    var signature = JSON.stringify(filter), layer = map.getLayer(id);
    if (!layer || filterCache[id] && filterCache[id].layer === layer && filterCache[id].signature === signature) return;
    filterCache[id] = {layer:layer,signature:signature}; stats.setFilter++; map.setFilter(id, filter);
  }
  function drivePalette() { if (driveModule) return driveModule.drivePalette.apply(null, arguments); }

  function driveTimeNote(c) {
    return driveOn && !(c._drivePrecision === "building" || c._drivePrecision === "facility") ? '<p class="lc-small lc-drive-note">Drive-time area available only for clinics with exact locations.</p>' : "";
  }
  function paintDriveTime() { if (driveModule) return driveModule.paintDriveTime.apply(null, arguments); }

  function driveLayers() { if (driveModule) return driveModule.driveLayers.apply(null, arguments); }

  window.RCMLocator.onLayers(driveLayers);
  function initDriveTime() {
    $("lc-population-layers").insertAdjacentHTML("beforeend", '<div class="lc-layer"><button type="button" class="lc-chip" id="lc-drive-toggle" role="switch" aria-checked="false" aria-describedby="lc-drive-note" aria-controls="lc-drive-legend">Drive-time areas</button><p class="lc-small" id="lc-drive-note">Drive-time areas shown only for clinics with exact locations. Times are by car, without traffic.</p><div class="lc-pop-legend" id="lc-drive-legend" hidden></div></div>');
    $("lc-drive-toggle").onclick = function() {
      if (!driveModule) { var button = this; button.setAttribute("aria-busy", "true"); ensureDrive().then(function() { button.removeAttribute("aria-busy"); button.click(); }).catch(function() { button.removeAttribute("aria-busy"); toast("Drive-time code could not load. Tap to retry."); }); return; }
      driveOn = !driveOn; this.setAttribute("aria-checked",String(driveOn)); $("lc-drive-legend").hidden = !driveOn;
      if (driveOn) { driveLayers(); topLayers(); }
      else if (map) {
        [90,60,30].forEach(function(n) { ["drive-" + n + "-outline","drive-" + n].forEach(function(id) { if (map.getLayer(id)) map.removeLayer(id); }); });
        if (map.getSource("drive")) map.removeSource("drive");
      }
      setOverlayCredit("drive",driveOn ? 'Drive times: openrouteservice 9.10 on OpenStreetMap (ODbL)' : null);
      el.card.querySelectorAll(".lc-drive-note").forEach(function(note) { note.remove(); });
      if (state.selected) { var driveSlot = el.card.querySelector('.lc-drive-slot'); if (driveSlot) driveSlot.innerHTML = driveTimeNote(BYID[state.selected]); measureExpanded(); }
    };
    paintDriveTime();
  }

  // POPCEN overlay: no source, archive header or tiles are requested before opt-in.
  var popOn = false, popMode = "ratio", popPopup = null;
  var popIds = ["pop-fill", "pop-hatch", "pop-outline"];
  var popRanges = { ratio: ["<70k", "70–100k", "100–150k", "150–250k", "≥250k"],
    population: ["<300k", "300–600k", "600k–1M", "1–1.5M", "≥1.5M"] };
  function popPalette() { if (populationModule) return populationModule.popPalette.apply(null, arguments); }

  function popColor() { if (populationModule) return populationModule.popColor.apply(null, arguments); }

  function popHatch() { if (populationModule) return populationModule.popHatch.apply(null, arguments); }

  function paintPopulation() { if (populationModule) return populationModule.paintPopulation.apply(null, arguments); }

  function populationLayers() { if (populationModule) return populationModule.populationLayers.apply(null, arguments); }

  window.RCMLocator.onLayers(populationLayers);
  window.addEventListener("rcm:popup-open", function (e) { if (e.detail !== "pop" && popPopup) popPopup.remove(); });
  function showPopulation(point, fromTap) {
    if (!popOn || !map || !map.getLayer("pop-fill")) return;
    // One popup per tap: pins and landmarks, then hazard areas, win over the population area underneath.
    var markers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot", "fa-clusters", "fa-points", "lm-points", "lm-clusters", "place-pin", "hz-fill", "hz-fill-2"].filter(function (id) { return !!map.getLayer(id); });
    if (fromTap && markers.length && map.queryRenderedFeatures(point, { layers: markers }).length) { if (popPopup) popPopup.remove(); return; }
    var features = map.queryRenderedFeatures(point, { layers: ["pop-fill", "pop-hatch"] });
    if (!features.length) { announce("No population area at this point. Move the map and try again."); return; }
    var p = features[0].properties;
    var lines = [p.name, "2024 population: " + num(+p.pop2024), "Dialysis clinics (hemodialysis): " + num(+p.hd_clinics),
      +p.hd_clinics === 0 ? "No clinic listed" : "People per clinic: " + num(+p.people_per_clinic)];
    if (popPopup) popPopup.remove();
    window.dispatchEvent(new CustomEvent("rcm:popup-open", {detail: "pop"}));
    popPopup = new window.maplibregl.Popup({ maxWidth: "270px", focusAfterOpen: false }).setLngLat(map.unproject(point))
      .setHTML('<div class="lc-pop-popup"><b>' + esc(lines[0]) + '</b><p>' + lines.slice(1).map(esc).join('<br>') + '</p></div>').addTo(map);
    announce(lines.join(". "));
  }
  function initPopulation() {
    initDriveTime();
    var slot = $("lc-population-layers");
    $("lc-layers").hidden = false;
    // Financial assistance integration: preserve independently registered layer controls.
    slot.insertAdjacentHTML("beforeend", '<div class="lc-layer"><button type="button" class="lc-chip" id="lc-pop-toggle" role="switch" aria-checked="false" aria-controls="lc-pop-options">Population</button>' +
      '<div id="lc-pop-options" hidden><div class="lc-pop-switch" role="group" aria-label="Population view">' +
      '<button type="button" class="lc-chip" id="lc-pop-ratio" aria-pressed="true">People per clinic</button>' +
      '<button type="button" class="lc-chip" id="lc-pop-total" aria-pressed="false" hidden>Population</button></div>' +
      '<div id="lc-pop-legend" class="lc-pop-legend" aria-label="Population legend"></div>' +
      '<p class="lc-pop-note">PSA 2024 POPCEN · July 1, 2024. Coverage: provinces and highly urbanized cities. A rough guide to access, not a measure of need. Clinics near borders also serve neighboring areas. Counts clinics, not machines or slots.</p>' +
      '<button type="button" class="lc-linkbtn" id="lc-pop-center">Area at map center</button></div></div>');

    $("lc-pop-toggle").addEventListener("click", function () {
      if (!populationModule) { var button = this; button.setAttribute("aria-busy", "true"); ensurePopulation().then(function() { button.removeAttribute("aria-busy"); button.click(); }).catch(function() { button.removeAttribute("aria-busy"); toast("Population code could not load. Tap to retry."); }); return; }
      popOn = !popOn;
      paintPopulation();
      this.setAttribute("aria-checked", String(popOn)); $("lc-pop-options").hidden = !popOn;
      if (popOn) {
        populationLayers(); topLayers();
        setOverlayCredit("pop", 'Boundaries: <a href="https://data.humdata.org/dataset/cod-ab-phl" target="_blank" rel="noopener">NAMRIA, PSA via OCHA HDX (CC BY-IGO)</a> · Population: <a href="https://psa.gov.ph/statistics/population-and-housing" target="_blank" rel="noopener">PSA 2024 POPCEN (July 1, 2024)</a>');
      } else {
        if (popPopup) popPopup.remove();
        popIds.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
        if (map.getSource("pop")) map.removeSource("pop");
        if (map.hasImage("pop-hatch-image")) map.removeImage("pop-hatch-image");
        setOverlayCredit("pop", null);
      }
      announce("Population layer " + (popOn ? "on" : "off"));
    });
    [["lc-pop-ratio", "ratio"], ["lc-pop-total", "population"]].forEach(function (pair) {
      $(pair[0]).addEventListener("click", function () {
        popMode = pair[1];
        $("lc-pop-ratio").setAttribute("aria-pressed", String(popMode === "ratio"));
        $("lc-pop-total").setAttribute("aria-pressed", String(popMode === "population"));
        if (popPopup) popPopup.remove(); paintPopulation();
      });
    });
    $("lc-pop-center").addEventListener("click", function () { showPopulation(map.project(map.getCenter())); });
    map.on("click", function (e) {
      var layers = ["clusters","pts","zpts","selected-dot","sel-pt"].filter(function(id) { return !!map.getLayer(id); });
      if (!layers.length || !map.queryRenderedFeatures(e.point,{layers:layers}).length) {
        if (detailsExpanded) collapseExpanded();
        else window.dispatchEvent(new CustomEvent("lc:close-drawers"));
      }
      showPopulation(e.point, true);
    });
    paintPopulation();
  }

  // House hero motif: defer until load/idle, CSS motion only, pause when out of view or hidden.
  function initHero() {
    var hero = document.querySelector(".kc-anim"), visible = false;
    if (!hero) return;
    function sync() {
      var run = visible && !document.hidden;
      if (hero.classList.contains("kc-running") !== run) hero.classList.toggle("kc-running", run);
    }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; sync(); }).observe(hero);
    document.addEventListener("visibilitychange", sync);
  }
  window.addEventListener("load", function () {
    if (window.requestIdleCallback) window.requestIdleCallback(initHero); else setTimeout(initHero, 500);
  });

  var selectedMarker = null, selectedElement = null, selectedOverlayId = null, selectedRoles = null, selectedFaces = [-1,-1], roleTimer = 0;
  // A selected pin with several active roles turns once every 4 s (CSS lc-pin-turn). Its front face carries the role
  // of each even half turn and its back face the role of each odd one; a face is redrawn only while it is turned away,
  // so the pin shows hospital, then hemodialysis, then YAKAP, then GAMOT, one per 180 degrees (William, Dec 20 2026).
  function pinFaceCss() {
    if (document.getElementById("lc-pinface-css")) return;
    var st = document.createElement("style"); st.id = "lc-pinface-css";
    st.textContent = ".lc-selected-marker.lc-pin-roles .lc-pin-face{position:absolute;inset:0;display:block;backface-visibility:hidden;-webkit-backface-visibility:hidden}" +
      ".lc-selected-marker.lc-pin-roles .lc-pin-back{transform:rotateY(180deg)}" +
      ".lc-selected-marker.lc-pin-roles .lc-pin-face>.lc-marker-icon{width:100%;height:100%}" +
      ".lc-selected-marker.lc-pin-roles .lc-pin-turn{position:relative}";
    document.head.appendChild(st);
  }
  function turnRoles() {
    clearTimeout(roleTimer);
    if (!selectedRoles || !selectedElement) return;
    var turn = selectedElement.querySelector(".lc-pin-turn"), faces = selectedElement.querySelectorAll(".lc-pin-face");
    var anim = turn && turn.getAnimations ? turn.getAnimations()[0] : null;
    var period = anim && anim.effect && anim.effect.getTiming ? Number(anim.effect.getTiming().duration) || 4000 : 4000;
    var t = anim && anim.currentTime != null ? Number(anim.currentTime) : 0;
    // Half turn h is centred on h * 180 degrees; the front shows even halves, the back odd ones.
    var half = Math.floor((t + period / 4) / (period / 2)), n = selectedRoles.length;
    var want = [half % 2 ? half + 1 : half, half % 2 ? half : half + 1];
    for (var i = 0; i < 2; i++) {
      var r = want[i] % n;
      if (faces[i] && selectedFaces[i] !== r) { faces[i].innerHTML = selectedRoles[r].svg; selectedFaces[i] = r; }
    }
    var shown = selectedRoles[half % n].type;
    selectedElement.style.setProperty("--lc-pin-color", markerColors[shown] || markerColors.hd);
    var left = period / 2 - ((t + period / 4) % (period / 2));
    roleTimer = setTimeout(turnRoles, Math.max(60, Math.min(left + 40, 500)));
  }
  var mapMoving = false, gestureMoving = false, statusDirty = false, updateDirty = false;
  function syncSelectedOverlay() {
    var c = state.selected && BYID[state.selected];
    if (!c || !detailsExpanded || !located(c) || !map || !mapReady) {
      if (selectedMarker) selectedMarker.remove();
      clearTimeout(roleTimer); selectedRoles = null;
      selectedMarker = selectedElement = selectedOverlayId = null; return;
    }
    if (!window.maplibregl || !map.project) return;
    if (!selectedMarker) {
      selectedElement = document.createElement("div"); selectedElement.className = "lc-selected-marker"; selectedElement.setAttribute("aria-hidden","true");
      selectedMarker = new maplibregl.Marker({element:selectedElement,anchor:"bottom"}).setLngLat([c.x,c.y]).addTo(map);
    }
    var type = markerType(c), shade = document.documentElement.getAttribute("data-shade");
    var roles = shade === "epaper" || reduce ? [] : markerRoles(c), key = c.id + spriteType(c) + shade + roles.join();
    if (selectedOverlayId !== key) {
      selectedOverlayId = key; selectedElement.style.setProperty("--lc-pin-color",shade === "epaper" ? "#111111" : markerColors[type]);
      selectedRoles = roles.length > 1 ? roles.map(function(t) { return {type:t, svg:spriteSvg(t === "hd" && c.g === "G" ? "hd-public" : t,!isPrecise(c))}; }) : null;
      selectedElement.innerHTML = '<i class="lc-beacon"></i><i class="lc-beacon"></i><span class="lc-pin-turn">' + (selectedRoles ?
        '<span class="lc-pin-face"></span><span class="lc-pin-face lc-pin-back"></span>' : spriteSvg(spriteType(c),!isPrecise(c))) + '</span>';
      selectedElement.classList.toggle("lc-pin-roles", !!selectedRoles);
      if (selectedRoles) { pinFaceCss(); selectedFaces = [-1,-1]; turnRoles(); }
      selectedMarker.setLngLat([c.x,c.y]);
    }
    var p = map.project([c.x,c.y]), padding = mapPadding();
    var visible = p.x >= (padding.left || 0) && p.y >= (padding.top || 0) && p.x <= el.map.clientWidth - (padding.right || 0) && p.y <= el.map.clientHeight - (padding.bottom || 0) && !document.hidden;
    selectedElement.hidden = !visible;
    selectedElement.classList.toggle("lc-marker-paused", !visible || mapMoving || reduce || document.documentElement.getAttribute("data-shade") === "epaper");
  }
  document.addEventListener("visibilitychange", syncSelectedOverlay);
  var hoverId = null;
  function highlight(id, fromList) {
    syncSelectedOverlay();
    if (fromList !== false && !id) hoverId = null;
    if (!map || !mapReady || !map.getSource("sel")) return;
    var c = id && BYID[id];
    var feats = [];
    if (c && located(c)) {
      feats.push({ type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] }, properties: { kind: "pt", selected: id === state.selected, color: c.z ? (hasKT(c) ? COLORS.kt : COLORS.pd) : COLORS[c.g] || COLORS.P } });
      var m = RADIUS_M[c.q];
      if (m && id === state.selected) {
        var px0 = m / (156543.03 * Math.cos(c.y * Math.PI / 180));
        feats.push({ type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] }, properties: { kind: "area", r0: px0 } });
      }
    }
    var outline = [];
    if (c && located(c) && id === state.selected && RADIUS_M[c.q]) {
      var radius = RADIUS_M[c.q] / 111320, coords = [];
      for (var step = 0; step <= 64; step++) { var angle = step * Math.PI / 32; coords.push([c.x + Math.cos(angle) * radius / Math.cos(c.y * Math.PI / 180),c.y + Math.sin(angle) * radius]); }
      outline.push({type:"Feature",geometry:{type:"LineString",coordinates:coords},properties:{}});
    }
    if (map.getSource("sel-outline")) setSource("sel-outline", {type:"FeatureCollection",features:outline});
    topLayers();
    setSource("sel", { type: "FeatureCollection", features: feats });
    if (map.getLayer("sel-area")) {
      var r = feats[1] ? feats[1].properties.r0 : 0;
      map.setPaintProperty("sel-area", "circle-radius", ["interpolate", ["exponential", 2], ["zoom"], 0, r, 22, r * Math.pow(2, 22)]);
    }
  }
  function setMe(p) {
    if (!map || !mapReady || !map.getSource("me")) return;
    setSource("me", { type: "FeatureCollection", features: p ? [{ type: "Feature", geometry: { type: "Point", coordinates: [p.x, p.y] }, properties: {} }] : [] });
  }

  function syncMap() {
    if (!map || !mapReady || !map.getSource("clinics")) return;
    refreshMarkers();
    setSource("zfac", zgeojson());
    var res = state.results;
    if ((!hasNamedSearch() && state.areaOnly) || !res.length) return;
    if (state.here && state.nearMode) {
      var pts = res.filter(located).slice(0, 40).map(function (c) { return [c.x, c.y]; }).concat([[state.here.x, state.here.y]]);
      if (fit(pts, 13)) pendingScopeFit = false;
    } else if (state.q || state.region || state.prov || state.muni || state.training) {
      if (fit(res.filter(located).map(function (c) { return [c.x, c.y]; }), 14)) pendingScopeFit = false;
    }
  }
  function fit(pts, maxZoom) {
    if (!pts.length) return false;
    var minX = 180, minY = 90, maxX = -180, maxY = -90;
    pts.forEach(function (p) { minX = Math.min(minX, p[0]); maxX = Math.max(maxX, p[0]); minY = Math.min(minY, p[1]); maxY = Math.max(maxY, p[1]); });
    map.fitBounds([[minX, minY], [maxX, maxY]], { padding: mapPadding(), maxZoom: Math.min(16, maxZoom || 16), animate: !reduce, duration: reduce ? 0 : 700 });
    return true;
  }

  function initMap() {
    var ml = window.maplibregl;
    if (!ml) { mapMessage("The map could not load. The list still works."); return; }
    if (BASEMAP.pmtiles && window.pmtiles) {
      var proto = new window.pmtiles.Protocol();
      ml.addProtocol("pmtiles", proto.tile);
    }
    try {
      map = new ml.Map({
        container: el.map, style: styleUrl(), transformStyle: function(previous, next) {
          Object.keys(next.sources || {}).forEach(function(id) {
            var source = next.sources[id];
            if (source.type === "vector" && BASEMAP.mode === "r2") source.maxzoom = 14;
          });
          return next;
        }, bounds: [[116.9, 4.5], [126.7, 21.2]], fitBoundsOptions: { padding: 10 },
        attributionControl: false, cooperativeGestures: false, dragRotate: false, pitchWithRotate: false,
        maxBounds: [[110, 0], [134, 25]], renderWorldCopies: false, maxZoom: 19
      });
    } catch (e) {
      mapMessage("Your browser cannot show the map. The list still works."); return;
    }
    // Register missing decorative basemap icons synchronously, including townhall.
    // The public style endpoint rejected retrieval (HTTP 403); retain its dated URL.
    map.on("styleimagemissing", function (e) {
      if (/^z-/.test(e.id)) { addIcons().catch(function() {}); return; }
      if (!map.hasImage(e.id)) map.addImage(e.id, {width: 1, height: 1, data: new Uint8Array(4)});
    });
    map.on("pitch", syncTiltButton);
    map.touchZoomRotate.disableRotation();
    map.addControl(new ml.NavigationControl({ showCompass: false }), "top-right");
    setAttribution();
    // basemap fallback (Dec 2 2026): our R2 Protomaps tiles first; OpenFreeMap ONCE per page load if the style JSON fails,
    // a basemap request fails, or no basemap tile arrives within CFG.fallbackMs. Never switches back (no loop).
    var canFallBack = !!CFG.fallback, fellBack = false, tileSeen = false, fbTimer = null;
    var OWN = { clinics: 1, zfac: 1, sel: 1, "sel-outline":1, me: 1, pop: 1, transport: 1 }; // Transport is not a basemap source.
    function fallBack() {
      if (!canFallBack || fellBack) return;
      fellBack = true; canFallBack = false; clearTimeout(fbTimer);
      console.info("basemap fallback: openfreemap");
      BASEMAP = CFG.fallback;
      setAttribution();
      map.setStyle(styleUrl());
    }
    if (canFallBack) {
      fbTimer = setTimeout(function () { if (!tileSeen) fallBack(); }, CFG.fallbackMs || 8000);
      map.on("data", function (e) {
        if (e && e.dataType === "source" && e.tile && !OWN[e.sourceId]) { tileSeen = true; clearTimeout(fbTimer); }
      });
    }
    var failed = false;
    map.on("error", function (e) {
      var msg = String(e && e.error && (e.error.message || e.error) || "");
      if (e && e.sourceId === "transport") return; // Transport module owns its loading/error state.
      if (e && e.sourceId === "pop") { announce("Population areas could not load. Check your connection, then turn Population off and on to retry."); return; }
      var err = e && e.error, sourceId = e && e.sourceId;
      var transportFailure = !!(err && Number(err.status || err.statusCode) >= 400) ||
        /failed to fetch|fetch failed|fetch error|network|failed to load|load failed|error loading|could not load|HTTP(?: error)?[ :]+[45]\d\d/i.test(msg);
      // Fetch can itself throw TypeError; JavaScript/property-access errors are not basemap failures.
      var scriptFailure = /cannot read|cannot set|undefined is|is not a function/i.test(msg) ||
        (err && err.name === "TypeError" && !/fetch|network|load/i.test(msg));
      var sources = (map.getStyle() || {}).sources || {};
      var basemapFailure = sourceId && !OWN[sourceId] && Object.prototype.hasOwnProperty.call(sources, sourceId) && transportFailure;
      var errorUrl = String(err && err.url || "");
      var styleFailure = !sourceId && transportFailure &&
        (errorUrl === styleUrl() || msg.indexOf(styleUrl()) >= 0 || /style(?:[ ._-]*json| JSON)|load(?:ing)? (?:the )?style/i.test(msg));
      if (canFallBack && !scriptFailure && (styleFailure || basemapFailure)) { fallBack(); return; }
      if (!mapReady && !failed && /fetch|network|load/i.test(msg)) {
        failed = true; mapMessage("Map needs a connection. The list still works.");
      }
    });
    map.on("sourcedata", function (e) { if (e.sourceDataType === "metadata") setAttribution(); });
    map.on("style.load", function () { shadedOn = null; labelSaved = {}; addLayers(); setAttribution(); });
    map.on("styledata", function () { overlayContrast(false); });
    map.on("load", function () {
      mapReady = true; mapMessage(""); syncTiltButton();
      if (!state.here && !hasNamedSearch()) idleJob("center-sort", function() { centerSort(state.results); if (state.mapResults && state.mapResults !== state.results) centerSort(state.mapResults); renderList(""); });
      map.once("idle", function() {
        idleJob("map-prewarm", function() { if (!mapMoving) map.triggerRepaint(); });
      });
      initPopulation();
      addLayers();
      if (state.selected) openCard(state.selected, { fromHistory: true });
      else syncMap();
    });
    map.on("click", "sel-pt", function () { if (state.selected) openCard(state.selected, {noFly:true,paintFirst:true}); });
    map.on("click", "clusters", function (e) {
      var f = e.features[0], src = map.getSource("clinics"), id = f.properties.cluster_id;
      // a stacked spot (clinics sharing one barangay or city point) opens a list instead of zooming forever
      Promise.all([Promise.resolve(src.getClusterLeaves(id, 300, 0)), Promise.resolve(src.getClusterExpansionZoom(id))]).then(function (r) {
        var leaves = r[0], z = r[1], a = leaves[0].geometry.coordinates, spread = 0;
        leaves.forEach(function (l) {
          spread = Math.max(spread, km({ y: a[1], x: a[0] }, { y: l.geometry.coordinates[1], x: l.geometry.coordinates[0] }));
        });
        if (spread < 0.08 || map.getZoom() >= 17) {
          showStack(leaves.map(function (l) { return l.properties.id; }));
          return;
        }
        var o = { center: f.geometry.coordinates, zoom: Math.min(z, 16) };
        if (reduce) map.jumpTo(o); else map.easeTo(o);
      });
    });
    map.on("click", "pts", function (e) {
      var ids = [];
      map.queryRenderedFeatures(e.point, { layers: ["pts"] }).forEach(function (f) {
        if (ids.indexOf(f.properties.id) < 0) ids.push(f.properties.id);
      });
      if (ids.length > 1) showStack(ids); else if (ids.length) openCard(ids[0], { noFly: true, paintFirst:true });
    });
    ["clusters", "pts"].forEach(function (l) {
      map.on("mouseenter", l, function () { map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", l, function () { map.getCanvas().style.cursor = ""; });
    });
    // Hover name tag: mouse, trackpad and pen only (touch taps open the card, which shows the name).
    (function () {
      if (!document.getElementById("lc-pintip-css")) {
        var st = document.createElement("style"); st.id = "lc-pintip-css";
        st.textContent = ".lc-pintip{position:absolute;left:0;top:0;z-index:4;pointer-events:none;max-width:260px;padding:6px 10px;border-radius:10px;" +
          "background:var(--card,#fff);color:var(--lc-ink,var(--text,#1e2a38));border:1px solid var(--lc-edge,var(--border,#d5dbe3));box-shadow:0 4px 14px rgba(15,21,32,.18);" +
          "font:600 13px/1.35 Manrope,system-ui,sans-serif;opacity:0;transition:opacity .12s;white-space:normal}" +
          ".lc-pintip.on{opacity:1}.lc-pintip small{display:block;font-weight:500;font-size:12px;opacity:.8;margin-top:2px}" +
          "html[data-shade=epaper] .lc-pintip{transition:none;box-shadow:none;border-color:#111}" +
          "@media (prefers-reduced-motion:reduce){.lc-pintip{transition:none}}";
        document.head.appendChild(st);
      }
      var tip = document.createElement("div"), box = map.getContainer(), key = null, seq = 0;
      tip.className = "lc-pintip"; tip.setAttribute("aria-hidden", "true"); box.appendChild(tip);
      var hide = function () { key = null; seq++; tip.classList.remove("on"); };
      var place = function (pt) {
        var w = tip.offsetWidth, h = tip.offsetHeight, bw = box.clientWidth, x = pt.x + 14, y = pt.y - h - 14;
        if (x + w > bw - 6) x = Math.max(6, pt.x - w - 14);
        if (y < 6) y = pt.y + 18;
        tip.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)";
      };
      var nameOf = function (id) { var c = BYID[id]; return c ? displayName(c) : ""; };
      var lastType = "mouse";
      box.addEventListener("pointermove", function (e) { lastType = e.pointerType || "mouse"; }, { passive: true });
      box.addEventListener("pointerdown", function (e) { if (e.pointerType === "touch") hide(); }, { passive: true });
      map.on("mousemove", function (e) {
        if (lastType === "touch" || mapMoving) { hide(); return; }
        var layers = ["pts", "clusters"].filter(function (id) { return !!map.getLayer(id); });
        var f = layers.length ? map.queryRenderedFeatures(e.point, { layers: layers }) : [];
        if (!f.length) { hide(); return; }
        var p = f[0].properties, k = p.cluster_id != null ? "c" + p.cluster_id : "p" + p.id;
        if (k !== key) {
          key = k; var my = ++seq;
          if (p.cluster_id != null) {
            var n = p.point_count;
            tip.innerHTML = esc(n.toLocaleString("en-US") + " places here") + "<small>Click to zoom in</small>";
            Promise.resolve(map.getSource("clinics").getClusterLeaves(p.cluster_id, 12, 0)).then(function (leaves) {
              if (my !== seq) return;
              var names = [];
              leaves.forEach(function (l) { var nm = nameOf(l.properties.id); if (nm && names.indexOf(nm) < 0 && names.length < 3) names.push(nm); });
              if (names.length) tip.innerHTML = esc(n.toLocaleString("en-US") + " places here") + "<small>" + esc(names.join(" · ")) + (n > 3 ? " and more" : "") + "</small>";
              place(e.point);
            }).catch(function () {});
          } else {
            var ids = [];
            f.forEach(function (x) { if (x.properties.id && ids.indexOf(x.properties.id) < 0 && x.layer.id === "pts") ids.push(x.properties.id); });
            var nm = nameOf(ids[0]);
            if (!nm) { hide(); return; }
            tip.innerHTML = esc(nm) + (ids.length > 1 ? "<small>+" + (ids.length - 1) + " more at this spot</small>" : "");
          }
          tip.classList.add("on");
        }
        place(e.point);
      });
      map.getCanvas().addEventListener("mouseleave", hide);
      map.on("movestart", hide);
      map.on("click", hide);
    })();
    map.on("movestart", function(e) { mapMoving = true; if (selectedElement) selectedElement.classList.add("lc-marker-paused"); if (e.originalEvent) { gestureMoving = true; panelBounds = null; } });
    var moveT = null;
    map.on("moveend", function () {
      mapMoving = false; syncSelectedOverlay();
      gestureMoving = false;
      if (updateDirty) { updateDirty = false; idleJob("gesture-update", function() { update({keepMap:true,chunked:true}); }); }
      if (statusDirty) { statusDirty = false; idleJob("status", paintStatus); }
      if (mapWrites.size) queueMapWrite("resume", function() {});
      if (listDirty) { listDirty = false; idleJob("resume-list", function() { renderWindow(true); }); }
      idleJob("status", paintStatus);
      if (detailsExpanded) return;
      if (!mapViewLimited()) {
        if (state.here || hasNamedSearch()) return;
        clearTimeout(moveT);
        moveT = setTimeout(function () { idleJob("center-sort", function() { if (mapMoving) return; centerSort(state.results); renderList(""); }); }, 200);
        return;
      }
      clearTimeout(moveT);
      moveT = setTimeout(function () { idleJob("viewport", function() { if (!mapMoving) update({keepMap:true,chunked:true,viewportOnly:true}); }); }, 150);
    });
    // follow the site theme (theme.js sets data-theme on <html>); act only when light/dark actually changes
    var wasDark = isDark(), wasShade = document.documentElement.getAttribute("data-shade");
    new MutationObserver(function () {
      requestAnimationFrame(function () {
        var d = isDark();
        var shade = document.documentElement.getAttribute("data-shade");
        if (d === wasDark && shade === wasShade) return;
        wasShade = shade;
        syncSelectedOverlay();
        spriteTypes().forEach(function(t) { ["z-" + t,"z-" + t + "-a"].forEach(function(id) { if (map.hasImage(id)) map.removeImage(id); }); });
        if (d === wasDark) { addIcons().then(addLayers).catch(function() { mapMessage("Map symbols could not load. The Centers list still works."); }); if (map.getLayer("clusters")) { map.setPaintProperty("clusters","circle-color",clusterColor()); map.setPaintProperty("clusters","circle-stroke-color",clusterColor()); } paintPopulation(); paintDriveTime(); return; }
        wasDark = d;
        map.setStyle(styleUrl());
      });
    }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "data-shade"] });
  }

  // ── near me ──────────────────────────────────────────────────────────────────────────────────────────────
  function nearMe() {
    loadIndexes();
    if (!navigator.geolocation) { locationOff("Your browser cannot share a location. Type your city instead."); return; }
    el.near.setAttribute("aria-busy", "true");
    el.near.classList.add("busy");
    navigator.geolocation.getCurrentPosition(function (pos) {
      el.near.removeAttribute("aria-busy"); el.near.classList.remove("busy");
      state.here = { y: pos.coords.latitude, x: pos.coords.longitude };
      state.nearMode = true;
      el.near.setAttribute("aria-pressed", "true");
      setMe(state.here);
      if (map && mapReady) map.jumpTo({center:[state.here.x, state.here.y], zoom:11});
      if (state.selected) closeCard();
      update();
    }, function () {
      el.near.removeAttribute("aria-busy"); el.near.classList.remove("busy");
      locationOff("Location is off. Type your city or province instead.");
    }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 300000 });
  }
  function locationOff(t) {
    el.msg.hidden = false;
    el.msg.innerHTML = "<p>" + esc(t) + "</p>";
    announce(t);
    el.q.focus();
  }

  // ── print the current list ────────────────────────────────────────────────────────────────────────────────
  function buildPrint() {
    var res = state.results;
    var rows = res.map(function (c) {
      return "<tr><td><b>" + esc(displayName(c)) + "</b><br>" + (c.z ? esc(c.lv) + ", " : "") + (c.g === "G" ? "Government" : "Private") + "</td><td>" + esc(address(c)) +
        "</td><td>" + esc((c.t || []).map(function (t) { return t[0]; }).join(" / ")) + "<br>" +
        esc((c.e || []).map(function (e) { return e[0]; }).join(" / ")) + "</td><td>" + esc(accText(c)) + "</td>" +
        (state.here ? "<td>" + (c._d != null ? fmtKm(c._d) : "") + "</td>" : "") + "</tr>";
    }).join("");
    var zs = res.some(function (c) { return c.z; }) && ZMETA ? " " + zSourceLine() : "";
    el.print.innerHTML = "<h1>Dialysis clinics: " + esc(el.count.textContent) + "</h1>" +
      "<p>" + esc(sourceLine() + zs) + " Printed " + fmtDate(todayIso()) + " from renalcarematters.com/kidney-care. " +
      "Call ahead: many locations are approximate, and accreditation can change.</p>" +
      "<table><thead><tr><th>Clinic</th><th>Address</th><th>Phone and email</th><th>PhilHealth</th>" +
      (state.here ? "<th>Straight-line distance</th>" : "") + "</tr></thead><tbody>" + rows + "</tbody></table>";
  }

  // ── wiring ───────────────────────────────────────────────────────────────────────────────────────────────
  function wire() {
    el.more.open = !matchMedia("(max-width: 600px)").matches;
    var intro = document.querySelector(".lc-intro"); if (intro) intro.open = false;
    var qT = null;
    el.q.addEventListener("input", function () {
      syncSearchClear();
      clearTimeout(qT);
      if (state.hereLabel) { state.hereLabel = null; state.here = null; state.nearMode = false; }
      // One letter matches thousands of listings and stalled phones (Dec 7 2026): search starts at two characters.
      var typed = el.q.value.trim();
      if (typed.length === 1) { if (state.q) { qT = setTimeout(function () { state.q = ""; update(); }, 250); } return; }
      qT = setTimeout(function () { state.q = el.q.value.trim(); loadIndexes(); if (state.selected) closeCard(); update(); }, 250);
    });
    if (el.clearSearch) el.clearSearch.addEventListener("click", function() {
      clearTimeout(qT); qT = null;
      if (state.selected) closeCard();
      state.q = ""; el.q.value = ""; syncSearchClear();
      if (state.hereLabel) { state.hereLabel = null; state.here = null; state.nearMode = false; }
      update(); el.q.focus({preventScroll:true});
    });
    syncSearchClear();
    el.q.form && el.q.form.addEventListener("submit", function (e) { e.preventDefault(); state.q = el.q.value.trim(); loadIndexes(); update(); el.listhead.focus(); });
    el.region.addEventListener("change", function () { state.region = el.region.value; refreshSelects(); update(); });
    el.prov.addEventListener("change", function () { state.prov = el.prov.value; refreshSelects(); update(); });
    el.muni.addEventListener("change", function () { state.muni = el.muni.value; update(); });
    el.sector.addEventListener("change", function () { state.sector = el.sector.value; update(); });
    el.year.addEventListener("change", function () { state.year = el.year.value; update(); });
    el.prec.addEventListener("change", function () { state.prec = el.prec.value; update(); });
    if (el.training) el.training.addEventListener("change", function () { setTraining(el.training.value); });
    el.area.addEventListener("change", function () {
      state.areaOnly = el.area.checked;
      if (!state.areaOnly && map && mapReady) { setSource("clinics", geojson()); setSource("zfac", zgeojson()); }
      update({ keepMap: true });
      if (!state.areaOnly) syncMap();
    });
    el.near.addEventListener("click", function () {
      if (state.nearMode && !state.hereLabel) {
        state.nearMode = false; state.here = null; el.near.setAttribute("aria-pressed", "false");
        setMe(null); update(); return;
      }
      if (state.hereLabel) { state.hereLabel = null; window.dispatchEvent(new CustomEvent("rcm:locator-place-cleared")); }
      nearMe();
    });
    el.clear.addEventListener("click", clearAll);
    el.printBtn.addEventListener("click", function () { buildPrint(); window.print(); });
    window.addEventListener("beforeprint", buildPrint);

    app.addEventListener("click", function (e) {
      // Native tel links use the published number even while formatters load.
      var t = e.target.closest("[data-act],.lc-open");
      if (!t) return;
      if (t.classList.contains("lc-open")) { t.setAttribute("aria-pressed", "true"); if (state.selected === t.dataset.id && detailsExpanded) collapseExpanded(); else openCard(t.dataset.id, {paintFirst:true}); return; }
      var owner = t.closest("[data-center]"), act = t.getAttribute("data-act"), c = findDetailRecord(owner ? owner.dataset.center : state.selected);
      if (act === "retry-details") { var retry = findDetailRecord(t.dataset.id); if (retry) hydrateDetails(retry); }
      else if (act === "tile-details") openCard(t.dataset.id, {paintFirst:true});
      else if (act === "home-lookup") openHomeLookup();
      else if (act === "expand") { if (detailsExpanded) collapseExpanded(); else setExpanded(true); }
      else if (act === "approx-info") { var info = document.getElementById(t.getAttribute("aria-controls")); if (info) { info.hidden = !info.hidden; t.setAttribute("aria-expanded", String(!info.hidden)); } }
      else if (act === "collapse") collapseExpanded();
      else if (act === "back") closeCard();
      else if (act === "clear") clearAll();
      else if (act === "twin") openCard(t.getAttribute("data-id"));
      else if (act === "copy" && c) copy(contactBlock(c), "Contact details copied");
      else if (act === "favorite" && c) toggleFavorite(c);
      else if (act === "remove-favorite") removeFavorite(t.dataset.id);
      else if (act === "favorites-toggle") { var favorites = $("lc-favorites"); favorites.hidden = !favorites.hidden; t.setAttribute("aria-expanded",String(!favorites.hidden)); }
      else if (act === "save-primary" && c) saveCenter("primary", c);
      else if (act === "save-backup" && c) saveCenter("backup", c);
      else if (act === "share" && c) shareCenter(c);
      else if (act === "connected" && c) loadExpandedContext(c);
      else if (act === "link" && c) copy(SITE + "?c=" + c.id, "Link copied");
    });
    el.list.addEventListener("mouseover", function (e) {
      var r = e.target.closest(".lc-row");
      var id = r && r.getAttribute("data-id");
      if (id !== hoverId && !state.selected) { hoverId = id; highlight(id, false); }
    });
    el.list.addEventListener("mouseleave", function () { if (!state.selected) { hoverId = null; highlight(null, false); } });
    document.addEventListener("keydown", function (e) {
      if (e.rcmFrontDialog || document.querySelector("#vid-lb.open,#rc-appearance:not([hidden])")) return;
      if (e.key === "Escape" && state.selected) {
        if (detailsExpanded) collapseExpanded(); else closeCard();
      }
      if (e.key === "Tab" && $("lc-expanded-dialog")) {
        var dialog = $("lc-expanded-dialog");
        var nodes = Array.from(dialog.querySelectorAll("button,a[href],input,textarea,select,summary,[tabindex]")).filter(function(node) {
          return !node.disabled && node.type !== "hidden" && !node.closest('[hidden],[inert]') &&
            (node.tabIndex >= 0 || node.matches("summary:not([tabindex])")) &&
            !Array.from(dialog.querySelectorAll("details:not([open])")).some(function(fold) { return fold.contains(node) && node !== fold.querySelector("summary"); });
        }), first = nodes[0], last = nodes[nodes.length-1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener("popstate", function () {
      if (videoHistoryPop) return;
      var m = /[?&]c=([a-zA-Z0-9_-]+)/.exec(location.search);
      if ((detailsExpanded || pendingExpandClose) && uiHistoryPop) {
        pendingExpandClose = false;
        var kept = state.selected; setExpanded(false, true);
        var keptUrl = new URL(location.href); keptUrl.searchParams.set("c", kept); keptUrl.searchParams.delete("card");
        history.replaceState(history.state, "", keptUrl.pathname + keptUrl.search); return;
      }
      else if (m && BYID[m[1]]) openCard(m[1], { fromHistory: true }); else closeCard(true);
    });

    setupToolLayout();
    var siteHeader = document.querySelector(".site-header");
    if (!window.ResizeObserver) requestAnimationFrame(measureSiteHeader);
    window.addEventListener("resize", function() { if (!window.ResizeObserver) requestAnimationFrame(measureSiteHeader); });


    if (siteHeader && window.ResizeObserver) new ResizeObserver(measureSiteHeader).observe(siteHeader);
    $("lc-tab-r").addEventListener("click", function(e) {
      if (!detailsExpanded || window.innerWidth < 820) return;
      e.stopImmediatePropagation(); setExpanded(false);
      var target = $("lc-details").querySelector("button,input,summary");
      if (target) target.focus({preventScroll:true});
    }, true);
    var areaLabel = el.area.closest("label");
    if (areaLabel) Array.from(areaLabel.childNodes).forEach(function(node) {
      if (node.nodeType === 3) node.textContent = node.textContent.replace("Only clinics in the map view", "Only results in the map view");
    });
    var onMq = function () { el.panel.inert = false; if (detailsExpanded) { setExpanded(false, true); setExpanded(true, true); } else if (map) map.resize(); };
    if (phoneMq.addEventListener) phoneMq.addEventListener("change", onMq); else phoneMq.addListener(onMq);
    if (window.ResizeObserver) new ResizeObserver(function () {
      app.style.setProperty("--lc-bar-h", el.bar.offsetHeight + "px");
    }).observe(el.bar);
    if (window.ResizeObserver) new ResizeObserver(function () {
      if (map) map.resize();
      finishPanelResize();
    }).observe(document.querySelector(".lc-mapwrap"));
    app.addEventListener("animationend", function(e) {
      if (e.target.matches(".lc-expanded-dialog")) finishPanelResize();
    });
    app.addEventListener("transitionend", function(e) {
      if (e.target.matches('.atl-drw,.lc-expanded-dialog,.lc-mapwrap')) finishPanelResize();
    });
    window.addEventListener("online", function () { if (!mapReady) { mapLoading = false; mapMessage(""); startMap(); } });
  }
  function clearAll() {
    allowedTypes().forEach(function(t) { state[t] = /^(hd|pd|kt)$/.test(t); if (state[t]) loadType(t); });
    Object.keys(faSub).forEach(function(k) { faSub[k] = true; });
    document.querySelectorAll("[data-subtype]").forEach(function(input) { input.checked = true; });
    el.q.value = ""; el.region.value = ""; el.sector.value = ""; el.year.value = ""; el.prec.value = "";
    el.prov.value = ""; el.muni.value = "";
    state.q = state.region = state.prov = state.muni = state.sector = state.year = state.prec = state.training = ""; trainingTurnedOnHospitals = false; syncTraining();
    state.nearMode = false; state.here = null; state.hereLabel = null; el.near.setAttribute("aria-pressed", "false"); setMe(null); window.dispatchEvent(new CustomEvent("rcm:locator-place-cleared"));
    writeShow();
    [el.hd, el.zkt, el.zpd].forEach(function (b) { if (b) b.setAttribute("aria-pressed", "true"); });
    refreshSelects();
    if (state.selected) closeCard();
    update();
    if (map && mapReady) map.fitBounds([[116.9, 4.5], [126.7, 21.2]], { padding: 10, animate: !reduce });
  }

  function initNHFRAbout() {
    var aboutFold = $("lc-about-tool"), body = aboutFold && aboutFold.querySelector(".lc-about");
    if (!body || $("lc-nhfr-source")) return;
    var sourceHeading = $("lc-h-data"), sourcePanel = sourceHeading && sourceHeading.closest(".lc-info-panel");
    var sourceBody = sourcePanel && sourcePanel.querySelector("div") || body;
    if (!$("lc-approx-about")) sourceBody.insertAdjacentHTML("beforeend", '<section id="lc-approx-about"><h3>Why some pins are approximate</h3><p>Many places do not have numbered street addresses. When an exact building location is unavailable, we show the published street, barangay center or town center. Ask for a nearby landmark when you call, or use Directions to search for the facility by name.</p></section>');
    var intro = $("lc-list-overview") || body.querySelector(".lc-intro .w-lead");
    if (intro) intro.textContent = "Find hemodialysis, peritoneal dialysis and transplant facilities from the PhilHealth lists and the DOH National Health Facility Registry. Filters also include licensed hospitals, clinical laboratories, blood service facilities and ambulance providers. Call ahead to confirm the service, coverage and address before traveling.";
    body.querySelectorAll("p").forEach(function(p) {
      if (p.textContent.indexOf("DOH-licensed transplant centers without a PhilHealth Z contract are not shown.") >= 0) p.textContent = p.textContent.replace("DOH-licensed transplant centers without a PhilHealth Z contract are not shown.", "Additional DOH-licensed NHFR transplant facilities are included, with PhilHealth accreditation or contract status listed separately.");
      if (p.textContent.indexOf("HD covers listed freestanding clinics, not all hospital units.") >= 0) p.textContent = p.textContent.replace("HD covers listed freestanding clinics, not all hospital units.", "Hemodialysis includes the PhilHealth clinic list and additional licensed NHFR dialysis facilities; coverage is not exhaustive.");
    });
    sourceBody.insertAdjacentHTML("beforeend", '<section id="lc-nhfr-source"><h3>DOH National Health Facility Registry (NHFR)</h3><p>' + safeLink("https://nhfr.doh.gov.ph/VActivefacilitiesList","Active facilities · Exported December 3, 2026") + '. DOH licensing and PhilHealth accreditation are separate. License validity dates are supplied values, not a separate audit of current validity. Counts include unmapped listings; these are searchable in Centers and have no map pin.</p><details class="lc-more" id="lc-water-labs"><summary>Dialysis-water testing laboratories · About list only</summary><div id="lc-water-labs-list" aria-live="polite"></div></details></section>');
    var fold = $("lc-water-labs"), loading = false;
    fold.addEventListener("toggle",function() {
      if (!fold.open || loading) return; loading = true;
      var slot = $("lc-water-labs-list"); slot.textContent = "Loading laboratories…";
      Promise.all([fetchJSON("/kidney-care/data/nhfr-water-labs-about.json"), ensureCard()]).then(function(payload) {
        var data = payload[0];
        var rows = Array.isArray(data) ? data : data.records || data.labs || data.entries || [];
        slot.innerHTML = '<p>Source: DOH NHFR · Exported December 3, 2026. Call ahead to confirm testing services and sample requirements.</p><ul>' + rows.map(function(c) { return '<li><b>' + esc(c.display_name || c.n || c.name) + '</b><p>' + esc(formatAddress(c.a || c.address || [c.barangay,c.c,c.p].filter(Boolean).join(", "))) + '</p><p>DOH-licensed (NHFR) · License validity (as published): ' + esc(fmtDate(c.license_validity || "Not published")) + '</p><p>Phone: ' + (c.phone ? phoneHtml(phoneValue(c.phone,c)) : "Not published") + ' · Email: ' + esc(c.email || "Not published") + '</p></li>'; }).join("") + '</ul>';
      }).catch(function() { loading = false; slot.textContent = "The list could not load. Close and reopen to retry."; });
    });

  }
  function boot(data) {
    META = data.meta;
    if ((data.c || []).length || (data.z || []).length) ["hd","pd","kt"].forEach(function(t) { typeMeta[t] = META; typeLoads[t] = Promise.resolve(); });
    (META.name_acronyms || []).forEach(function (t) { acronyms.add(t); });
    ZMETA = META.z || null;
    ALL = data.c;
    ALL.forEach(function(c) { c._drivePrecision = c.q; indexGeography(c); });
    ZALL = ZMETA ? (data.z || []) : [];
    EVERY = ALL.concat(ZALL); EVERY.forEach(indexGeography);
    mergeServices();
    var order = function (c) { var i = META.regions.indexOf(c.r); return i < 0 ? 99 : i; };
    EVERY.sort(function (a, b) {       // one list, Z Benefits facilities among the clinics of their city
      return order(a) - order(b) || (a.p < b.p ? -1 : a.p > b.p ? 1 : 0) || (a.m < b.m ? -1 : a.m > b.m ? 1 : 0) ||
        (a.n < b.n ? -1 : a.n > b.n ? 1 : 0);
    });
    EVERY.forEach(function (c) {
      // Mixed-case records are evidence of abbreviations; all-uppercase prose is not.
      if (c.n !== c.n.toUpperCase()) (c.n.match(/\b[A-Z]{2,6}\b/g) || []).forEach(function (t) { acronyms.add(t); });
    });
    EVERY.forEach(function (c) { c._name = displayName(c); c._h = hay(c); BYID[c.id] = c; });

    options(el.region, META.regions.filter(function (r) { return EVERY.some(function (c) { return c.r === r; }); }), "All regions");
    refreshSelects();
    wire();
    heroFind();
    initShow(); initNHFRAbout();
    initJourneys(); paintSaved();

    app.style.setProperty("--lc-bar-h", el.bar.offsetHeight + "px");
    app.classList.add("lc-ready");
    var m = /[?&]c=([a-zA-Z0-9_-]+)/.exec(location.search);
    update();
    function revealDirect() {
      if (!m) return;
      if (BYID[m[1]]) {
        m[1] = BYID[m[1]].id;
        services(BYID[m[1]]).forEach(function(type) { if (allowedTypes().indexOf(type) >= 0) state[type] = true; });
        update();
        var directUrl = new URL(location.href), wantsCard = directUrl.searchParams.get("card") === "1";
        directUrl.searchParams.delete("card");
        var tileUrl = directUrl.pathname + directUrl.search;
        directUrl.searchParams.delete("c");
        history.replaceState({}, "", directUrl.pathname + directUrl.search);
        history.pushState({lcTile:true,c:m[1]}, "", tileUrl);
        openCard(m[1], { fromHistory: true });
        if (wantsCard) setExpanded(true);
        window.dispatchEvent(new CustomEvent("lc:details"));
        // Dec 18 2026 review: a shared ?c= link opened the card 1,800 px down while the page stayed on the hero.
        requestAnimationFrame(function() { app.scrollIntoView({block:"start"}); });
      }
      else {
        el.msg.hidden = false;
        el.msg.innerHTML = "<p><b>That clinic is not on PhilHealth’s latest list</b> (" + esc(fmtDate(META.as_of)) +
          "). It may have closed, changed its name or not renewed its accreditation. Search the list below for clinics nearby.</p>";
      }
    }
    if (m && !BYID[m[1]] && (/^[a-f0-9]{8}$/.test(m[1]) || /^doh25-/.test(m[1]) || /^nhfr-/.test(m[1]) && !NHFR_TYPES.some(function(t) { return state[t]; }))) {
      Promise.all(["hd","pd","kt"].map(function(t) { return loadType(t); })).then(revealDirect);
    } else if (m && !BYID[m[1]]) {
      var nhfrActive = NHFR_TYPES.filter(function(type) { return state[type]; });
      if (/^prc-/.test(m[1])) { state.blood = true; nhfrActive = ["blood"]; }
      if (/^(nhfr-|prc-)/.test(m[1]) && nhfrActive.length) {
        Promise.all(nhfrActive.map(function(type) { return Promise.resolve(loadType(type)).then(function() { return fetchJSON(((CFG.optional || {})[type] || {}).index || "/kidney-care/data/" + type + "/" + type + "-index.json"); }).then(function(data) {
          var row = fullRecords(data).find(function(row) { return row[0] === m[1]; });
          if (!row) return;
          var manifest = compactMeta[type], region = Object.keys(manifest.regions).find(function(key) { return key === row[5]; });
          if (!region && manifest.activation_groups) region = Object.keys(manifest.activation_groups).find(function(key) { return manifest.activation_groups[key].indexOf(row[5]) >= 0; });
          return region ? loadNeededRegions(type,null,[region]) : null;
        }); }).concat(["hd","pd","kt"].map(function(t) { return loadType(t); }))).then(revealDirect).catch(function() { el.msg.hidden = false; el.msg.textContent = "Details could not load. Reload to retry."; });
      } else {
      var directType = /^yk-/.test(m[1]) ? "yakap" : /^gm-/.test(m[1]) ? "gamot" : /^tb-/.test(m[1]) ? "tbdots" : /^ab-/.test(m[1]) ? "abtc" : /^hv-/.test(m[1]) ? "hiv" : /^as-/.test(m[1]) ? "asc" : /^c[st]-/.test(m[1]) ? "cancer" : faEnabled ? "assist-local" : null;
      if (directType) Promise.all([loadType(directType), directType === "assist-local" ? loadNational() : Promise.resolve()]).then(revealDirect);
      else revealDirect();
      }
    } else revealDirect();
    if (!m && innerHeight >= innerWidth && new URLSearchParams(location.search).has("show")) openList();
    var go = function () { startMap(); };
    var later = function () {
      if (window.requestIdleCallback) window.requestIdleCallback(go, { timeout: 1200 }); else setTimeout(go, 200);
    };
    if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  }

  if (window.requestIdleCallback) requestAnimationFrame(function() { window.requestIdleCallback(function() {
    [CFG.cardScript, CFG.phoneScript].filter(Boolean).forEach(function(url) { var link = document.createElement("link"); link.rel = "prefetch"; link.as = "script"; link.href = url; document.head.appendChild(link); });
  }, {timeout:250}); });
  CFG.data = CFG.counts || "/kidney-care/data/build-counts.json";
  phoneDrawers();
  fetch(CFG.data).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function(data) {
    CFG.buildCounts = data.services;
    countsBoot = true;
    boot({meta:{regions:[],name_acronyms:[]},c:[],z:[]});
  }).catch(function () {
    el.count.textContent = "The clinic list could not load.";
    el.msg.hidden = false;
    el.msg.innerHTML = "<p>The clinic list could not load. Check your connection and reload the page, or open " +
      '<a href="' + esc(CFG.sourceUrl) + '">PhilHealth’s list</a>.</p>';
  });
})();

/* Information previews stay readable before expanding, including without JavaScript. */
(function(){
  var reference=document.getElementById('lc-how-to'),cards=Array.from(document.querySelectorAll('.lc-info-preview'));
  if(!reference||!cards.length)return;
  var frame=0;
  function measure(){
    frame=0;
    cards.forEach(function(card){
      var body=card.querySelector('.lc-preview-body'),button=card.querySelector('.lc-preview-toggle');
      var sameRow=Math.abs(reference.getBoundingClientRect().top-card.getBoundingClientRect().top)<8;
      var cap=sameRow?Math.max(240,reference.getBoundingClientRect().height):360;
      card.style.setProperty('--lc-preview-height',cap+'px');
      card.classList.add('lc-preview-ready');
      var natural=body.scrollHeight,heading=card.querySelector('.lc-preview-heading').getBoundingClientRect().height;
      var overflow=natural>cap-heading-34;
      card.classList.toggle('has-overflow',overflow);button.hidden=!overflow;
      if(!overflow){card.classList.remove('is-expanded');button.setAttribute('aria-expanded','false');}
      button.setAttribute('aria-label',(card.classList.contains('is-expanded')?'Show less ':'Show all ')+card.querySelector('h2').textContent+' information');
    });
  }
  function schedule(){if(!frame)frame=requestAnimationFrame(measure);}
  cards.forEach(function(card){
    var button=card.querySelector('.lc-preview-toggle'),body=card.querySelector('.lc-preview-body'),label=card.querySelector('h2').textContent;
    function expand(on){card.classList.toggle('is-expanded',on);button.setAttribute('aria-expanded',String(on));button.setAttribute('aria-label',(on?'Show less ':'Show all ')+label+' information');}
    button.addEventListener('click',function(){expand(!card.classList.contains('is-expanded'));});
    body.addEventListener('focusin',function(){if(card.classList.contains('has-overflow'))expand(true);});
    new MutationObserver(schedule).observe(body,{subtree:true,childList:true,characterData:true});
  });
  new ResizeObserver(schedule).observe(reference);window.addEventListener('resize',schedule);document.addEventListener('rc-textsizechange',schedule);reference.addEventListener('toggle',schedule);schedule();
})();
