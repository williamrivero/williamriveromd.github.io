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
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var phoneMq = window.matchMedia("(max-width: 640px)");

  var $ = function (id) { return document.getElementById(id); };
  var el = {
    q: $("lc-q"), near: $("lc-near"), region: $("lc-region"), prov: $("lc-prov"), muni: $("lc-muni"),
    sector: $("lc-sector"), year: $("lc-year"), prec: $("lc-prec"), clear: $("lc-clear"), area: $("lc-area"),
    count: $("lc-count"), live: $("lc-live"), list: $("lc-list"), card: $("lc-card"), panel: $("lc-panel"),
    msg: $("lc-msg"), mapmsg: $("lc-mapmsg"), map: $("lc-map"), print: $("lc-print"), printBtn: $("lc-printbtn"),
    bar: $("lc-bar"), toast: $("lc-toast"), listhead: $("lc-listhead"), more: $("lc-more"),
    hd: $("lc-hd"), zkt: $("lc-zkt"), zpd: $("lc-zpd")
  };

  // Hospital context: card callbacks keep optional context out of the core data.
  var cardCallbacks = [];
  var META = null, ZMETA = null, ALL = [], ZALL = [], EVERY = [], BYID = {}, today = todayIso();
  var state = { q: "", region: "", prov: "", muni: "", sector: "", year: "", prec: "", here: null, nearMode: false,
                areaOnly: true, results: [], selected: null, hd: true, kt: true, pd: true };
  var map = null, mapReady = false, mapLoading = false, lastFocus = null, panelBounds = null;

  // One service selection drives the list, map, counts, and marker key.
  var about = document.querySelector("#lc-about-tool .lc-about");
  if (about && !$("lc-record-counts")) about.insertAdjacentHTML("beforeend", '<p>PhilHealth counts are accreditation records per program. One facility may offer YAKAP, GAMOT and TB-DOTS: it has one map pin with all its program badges and appears when any of its programs is shown. Record totals can exceed the number of unique facilities. Possible duplicates remain separate.</p>');
  var NHFR_TYPES = ["hospitals","laboratories","blood","ambulance"];
  var TYPE_NAMES = {hd:"Hemodialysis",pd:"PD",kt:"Transplant",yakap:"YAKAP primary care",gamot:"GAMOT providers",tbdots:"TB-DOTS","assist-local":"Financial assistance",hospitals:"Hospitals",laboratories:"Clinical laboratories",blood:"Blood service facilities",ambulance:"Ambulance providers"};
  var FA_NAMES = {dswd:"DSWD office",pcso:"PCSO branch",malasakit:"Malasakit Center",cswdo:"CSWDO/MSWDO",mayor:"Mayor’s office assistance desk",congressional:"Congressional district office"};
  var faSub = {dswd:true,pcso:true,malasakit:true,cswdo:true,mayor:true,congressional:true};
  var preview = /(?:^|\.)pages\.dev$/.test(location.hostname) || /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  var faEnabled = location.hostname !== "renalcarematters.com" && location.hostname !== "www.renalcarematters.com" && (preview || new URLSearchParams(location.search).get("fa") === "1");
  var geographicNames = new Set();
  function indexGeography(c) {
    [c.c,c.m,c.p,c.r].filter(Boolean).forEach(function(value) {
      var full = expand(value);
      geographicNames.add(full);
      var base = full.replace(/\b(?:province|city)\b/g, " ").replace(/\s+/g, " ").trim();
      if (base) geographicNames.add(base);
    });
  }
  var regionLoads = {}, regionIngest = {}, nhfrCounts = {};
  var typeLoads = {}, typeErrors = {}, typeMeta = {}, searchIndexes = {}, indexLoads = {}, homeLookup = [];
  function allowedTypes() { return Object.keys(TYPE_NAMES).filter(function(t) { return t !== "assist-local" || faEnabled; }); }
  function services(c) { return c._services || c.types || (c._type ? [c._type] : c.z ? (hasKT(c) ? ["kt"] : []).concat(hasPD(c) ? ["pd"] : []) : ["hd"]); }
  function located(c) { return typeof c.x === "number" && typeof c.y === "number" && (c._type !== "assist-local" || c.pr === "p"); }
  function badgesHtml(c) { return services(c).map(function(t) { return '<span class="lc-service">' + esc(t === "assist-local" && c._malasakit ? "Malasakit Center" : t === "yakap" ? "YAKAP" : t === "gamot" ? "GAMOT" : TYPE_NAMES[t]) + '</span>'; }).join(""); }
  function serviceKey(c) {
    return c.n.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, "").trim().replace(/\s+/g," ").replace(/(?:\s+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc))+$/, "") + "|" + (c.c || c.m || "").toLowerCase();
  }
  function mergeServices() {
    var identities = {}, merged = [];
    EVERY.forEach(function(c) {
      var key = c.facility_id || (/^(hospitals|laboratories|blood|ambulance)$/.test(c._type) ? c.id : c._pending ? c.id : c.ukey || serviceKey(c));
      if (c.ukey_ambiguous && !c.facility_id) key = c.id;
      var old = identities[c.f] || identities[key];
      if (old && !c.facility_id && !c.f && !c.zf && old.s && c.s && fold(old.s) !== fold(c.s)) { key += "|" + fold(c.s); old = identities[key]; }
      if (!old && c.zf) old = identities[c.zf];
      if (old) {
        if (c.z) old._zRecord = c;
        old._optional = (old._optional || []).concat(c._type ? [c] : c._optional || []).filter(function(record,i,rows) { return record.id !== old.id && rows.findIndex(function(v) { return v.id === record.id; }) === i; });
        old._services = Array.from(new Set(services(old).concat(services(c))));
        old._h = (old._h || hay(old)) + " " + (c._h || hay(c));
        if (located(c) && (!located(old) || isPrecise(c) && !isPrecise(old) || isPrecise(c) === isPrecise(old) && c.id < (old._coordinateId || old.id))) { old.x = c.x; old.y = c.y; old.q = c.q; old.pr = c.pr; old._coordinateId = c.id; }
        old.record_ids = Object.assign({}, old.record_ids || {}, c.record_ids || {});
        old.zp = Array.from(new Set((old.zp || []).concat(c.zp || [])));
        BYID[c.id] = old;
      } else { c._services = services(c); identities[key] = c; identities[c.id] = c; merged.push(c); }
    });
    EVERY = merged;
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
  var currentHistory = history.state, uiHistoryPop = false;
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
    if (memory) { listMemory = memory; ["q","region","prov","muni","sector","year","prec"].forEach(function(key) { state[key] = memory[key] || ""; if (el[key]) el[key].value = state[key]; }); }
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
    c._raw = record; c.g = record.sector || (/government|public/i.test(record.ownership || "") ? "G" : /private/i.test(record.ownership || "") ? "P" : null);
    c._type = type; c._publishedAddress = c.a; c.s = c.a; c.a = null; c.m = c.c; c.q = c.precision || (c.pr === "p" ? "facility" : "city_center");
    c._sub = c.sub || c.subtype || c.office_type || c.kind || c.type || "cswdo";
    if (/mswdo|social|cswdo/i.test(c._sub)) c._sub = "cswdo";
    if (/mayor/i.test(c._sub)) c._sub = "mayor";
    if (/district|congress/i.test(c._sub)) c._sub = "congressional";
    if (!c.ukey && type !== "assist-local") c.ukey = serviceKey(c);
    indexGeography(c); c._name = displayName(c); c._h = hay(c); return c;
  }
  function fetchJSON(url) { return fetch(url).then(function(r) { if (!r.ok) throw new Error("Data unavailable"); return r.json(); }); }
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
      Object.assign(c, normalizeOptional(raw,c._type), linked); c._pending = false;
      return c;
    });
  }
  function hydrateDetails(c) {
    if (!c._pending) return;
    c._detailError = false;
    loadDetails(c).then(function() {
      document.querySelectorAll('[data-detail-id="' + c.id + '"]').forEach(function(slot) {
        var template = document.createElement("template"); template.innerHTML = optionalCard(c);
        var replacement = template.content.querySelector('[data-detail-id]');
        if (replacement) slot.replaceChildren.apply(slot, Array.from(replacement.childNodes));
      });
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { slot.outerHTML = panelActions(c); });
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { var header = slot.previousElementSibling; if (header && header.matches('.lc-panel-header')) header = header.querySelector('.lc-facility-header'); if (header && header.matches('.lc-facility-header')) { var expanded = header.closest('.lc-expanded-dialog'); header.outerHTML = editorialHeader(c); if (expanded) expanded.querySelector('.lc-cn').id = 'lc-expanded-name'; } });
      if (typeof renderWindow === "function") renderWindow(true);
      cardTemplates.clear();
    }).catch(function() {
      c._detailError = true; cardTemplates.clear();
      document.querySelectorAll('[data-panel-actions="' + c.id + '"]').forEach(function(slot) { slot.outerHTML = panelActions(c); });
      document.querySelectorAll('[data-detail-id="' + c.id + '"]').forEach(function(slot) { slot.innerHTML = '<p role="status">Details couldn&#39;t load. Try again</p><button type="button" class="lc-btn" data-act="retry-details" data-id="' + esc(c.id) + '">Retry</button>'; });
    });
  }
  function firstRegion() {
    var point = state.here ? {lng:state.here.x,lat:state.here.y} : map && map.getCenter ? map.getCenter() : {lng:121,lat:14.6};
    return point.lat > 14.3 && point.lat < 14.9 && point.lng > 120.8 && point.lng < 121.2 ? "NCR" : point.lat >= 12.5 ? "Luzon" : point.lat >= 9.3 ? "Visayas" : "Mindanao";
  }
  function loadType(type, point) {
    if (!/^(yakap|gamot|tbdots|assist-local|hospitals|laboratories|blood|ambulance)$/.test(type) || typeLoads[type]) return typeLoads[type];
    var conf = (CFG.optional || {})[type] || {};
    delete typeErrors[type];
    typeLoads[type] = fetchJSON(conf.data || "/kidney-care/data/" + type + "/" + type + (type === "tbdots" || NHFR_TYPES.indexOf(type) >= 0 ? "-first" : "") + ".json").then(function(data) {
      typeMeta[type] = data.meta || {};
      if (type === "assist-local") homeLookup = data.lookup || [];
      function ingest(payload) {
        delete typeErrors[type];
        decodeCompact(payload).forEach(function(record) { var c = normalizeOptional(record,type); EVERY.push(c); BYID[c.id] = c; });
        mergeServices(); EVERY.forEach(function(c) { BYID[c.id] = c; }); refreshSelects(); update({keepMap:true});
      }
      if (!data.regions) { ingest(data); return; }
      compactMeta[type] = data;
      if (NHFR_TYPES.indexOf(type) >= 0) { regionIngest[type] = ingest; return loadNeededRegions(type, point); }
      var first = firstRegion(), root = "/kidney-care/data/" + type + "/";
      return fetchJSON(root + data.regions[first]).then(function(payload) {
        ingest(payload);
        idleJob("compact-rest-" + type, function() {
          Object.keys(data.regions).filter(function(region) { return region !== first; }).forEach(function(region) {
            fetchJSON(root + data.regions[region]).then(ingest).catch(function() { typeErrors[type] = "Some regions unavailable. Reload to retry."; showStatus(); });
          });
        });
      });
    }).catch(function() { typeErrors[type] = "Data unavailable. Try again."; delete typeLoads[type]; }).finally(function() { update({keepMap:true}); });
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
    if (state.region) { var exact = keys.filter(function(k) { return regionKey(k) === regionKey(state.region); }); if (exact.length) return exact; }
    if (state.q && searchIndexes[type]) {
      var tokens = expand(state.q).split(" ").filter(Boolean), regions = new Set();
      searchIndexes[type].forEach(function(row) {
        var text = " " + expand(geographicNames.has(tokens.join(" ")) ? [row[2],row[4],row[5],expand(row[8]) === tokens.join(" ") ? row[8] : "",row[9]].join(" ") : row.slice(1).flat().join(" "));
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
      if (!regionLoads[key]) regionLoads[key] = fetchJSON("/kidney-care/data/" + type + "/" + compactMeta[type].regions[region]).then(regionIngest[type]).catch(function(error) { delete regionLoads[key]; typeErrors[type] = "Some regions unavailable. Try again."; throw error; });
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
          hospital._services = Array.from(new Set(services(hospital).concat(["assist-local"]))); hospital._malasakit = true;
          var record = normalizeOptional({id:badge.id,n:badge.name,a:badge.address,c:hospital.m,p:hospital.p,r:hospital.r,subtype:"malasakit",source_url:badge.source,service_url:badge.url,service_confirmed:true,phone:badge.phone || null},"assist-local");
          record._meta = {source_name:"Official assistance directory",source_url:badge.source,published:null,extracted:manifest.snapshot,coverage:manifest.coverage};
          hospital._optional = (hospital._optional || []).concat(record); BYID[record.id] = record;
        });
        var seen = new Set();
        shards.forEach(function(collection) { collection.features.forEach(function(feature) {
          var p = feature.properties; if (seen.has(p.id)) return; seen.add(p.id);
          var hospital = p.type === "malasakit" && EVERY.find(function(c) { return fold(c.n) === fold(p.name) || c.id === p.match; });
          if (hospital) { hospital._services = Array.from(new Set(services(hospital).concat(["assist-local"]))); hospital._malasakit = true; return; }
          var precise = /building|grounds|rooftop|verified/i.test(p.precision || "") && !/approximate|unverified/i.test(p.precision || "");
          var c = normalizeOptional({id:p.id,n:p.name,a:p.address,c:p.city || null,p:p.province || null,r:p.region || null,
            x:feature.geometry.coordinates[0],y:feature.geometry.coordinates[1],pr:precise ? "p" : null,subtype:p.type,
            service_url:p.url || p.source,service_confirmed:true,phone:p.phone || null},"assist-local");
          c._meta = {source_name:"Official assistance directory",source_url:p.source,published:null,extracted:manifest.snapshot,coverage:manifest.coverage};
          EVERY.push(c); BYID[c.id] = c;
        }); }); refreshSelects(); update({keepMap:true});
      });
    }).catch(function() { toast("National assistance directory unavailable. Local coverage may still be shown."); });
    return nationalPromise;
  }
  function loadIndexes() {
    return Promise.all(allowedTypes().filter(function(t) { return /^(yakap|gamot|tbdots|assist-local)$/.test(t) && (t !== "tbdots" || state.tbdots) || NHFR_TYPES.indexOf(t) >= 0 && state[t]; }).map(function(t) {
      if (indexLoads[t]) return indexLoads[t];
      var conf = (CFG.optional || {})[t] || {};
      return indexLoads[t] = Promise.all([fetchJSON(conf.index || "/kidney-care/data/" + t + "/" + t + "-index.json"), conf.addresses ? fetchJSON(conf.addresses).catch(function() { return []; }) : Promise.resolve([])]).then(function(payload) {
        var data = payload[0], addresses = new Map(payload[1]);
        fullRecords(data).forEach(function(row) { if (Array.isArray(row)) searchAddresses[row[0]] = row[6] || addresses.get(row[0]) || ""; });
        searchIndexes[t] = (fullRecords(data).length ? fullRecords(data) : data.index || data.rows || []).map(function(row) { return Array.isArray(row) ? row.concat(addresses.get(row[0]) || "") : row; });
        if (t === "assist-local" && conf.nationalIndex) return fetchJSON(conf.nationalIndex).then(function(rows) { searchIndexes[t] = searchIndexes[t].concat(rows); });
      }).catch(function() { delete indexLoads[t]; searchIndexes[t] = []; });
    })).then(function() { if (typeof document === "undefined" || !document) return; refreshRegions(); Object.keys(searchIndexes).forEach(function(type) { searchIndexes[type].forEach(function(row) { indexGeography(Array.isArray(row) ? {c:row[2],p:row[4],r:row[5]} : row); }); }); update({keepMap:true}); });
  }
  function hiddenMatches() {
    if (!state.q && !state.nearMode) return {count:0,types:[]};
    // Register every lazy row before deciding whether this query names a place.
    Object.keys(searchIndexes).forEach(function(type) {
      searchIndexes[type].forEach(function(row) { indexGeography(Array.isArray(row) ? {c:row[2],p:row[4],r:row[5]} : row); });
    });
    var tokens = expand(state.q).split(" ").filter(Boolean), ids = new Set(), types = new Set();
    EVERY.forEach(function(c) {
      var hidden = services(c).filter(function(t) { return !state[t] && allowedTypes().indexOf(t) >= 0; });
      if (hidden.length && matches(c,tokens,true) && (!state.nearMode || located(c) && km(state.here,c) <= NEAR_KM)) {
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
        var text = expand(geographicNames.has(tokens.join(" ")) ? (Array.isArray(row) ? [row[2],row[4],row[5],expand(row[8]) === tokens.join(" ") ? row[8] : "",row[9]].join(" ") : [row.c,row.p,row.r].join(" ")) : (Array.isArray(row) ? row.slice(1).join(" ") : [row.n,row.a,row.c].join(" ")));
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
  function paintStatus() {
    if (!$("lc-show")) return;
    var tokens = expand(state.q).split(" ").filter(Boolean);
    var bounds = (state.areaOnly || phoneMq.matches) && map && mapReady ? map.getBounds() : null;
    allowedTypes().forEach(function(t) {
      var button = document.querySelector('#lc-show button[data-type="' + t + '"]');
      if (!button) return;
      var count = EVERY.filter(function(c) { return services(c).indexOf(t) >= 0 && matches(c,tokens,true) && (c._type !== "assist-local" || located(c)) && (!state.nearMode || !state.here || located(c) && km(state.here,c) <= NEAR_KM) && (!bounds || !located(c) || bounds.contains([c.x,c.y])); }).reduce(function(n,c) { return n + ((c.record_ids || {})[t] || [c.id]).length; },0);
      var unloaded = /yakap|gamot|tbdots|assist-local|hospitals|laboratories|blood|ambulance/.test(t) && !typeMeta[t];

      if (state[t]) count = state.results.filter(function(c) { return services(c).indexOf(t) >= 0; }).reduce(function(n,c) { return n + ((c.record_ids || {})[t] || [c.id]).length; },0);
      var meta = typeMeta[t];
      var published = nhfrCounts[t] || (CFG.buildCounts || {})[t === "assist-local" ? "assistance" : t];
      button.setAttribute("aria-pressed",String(!!state[t]));
      button.innerHTML = markerSvg(t) + '<span class="lc-show-label">' + esc(TYPE_NAMES[t]) + '</span><span class="lc-show-count"></span>';
      var countNode = button.querySelector(".lc-show-count");
      var busy = !!(typeLoads[t] && !meta && !typeErrors[t]);
      var text = typeErrors[t] ? "Retry" : busy ? "Loading…" : unloaded ? (published ? num(published.records) + " source records" : "Not loaded") : num(count);
      countNode.dataset.testid = "locator-type-count-" + t;
      button.setAttribute("aria-busy",String(busy)); button.title = typeErrors[t] || (busy ? "Loading service listings" : unloaded && published ? published.scope + (published.by_region ? "; By region: " + JSON.stringify(published.by_region) + "; Activation regions: " + JSON.stringify(published.by_activation_region) : "; By subtype: " + JSON.stringify(published.by_subtype)) : "Counts in this view");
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
    }).join("") + '<span>Precision labels identify approximate locations</span><span>Numbered circle: several facilities</span>';

  }
  function initShow() {
    // UI glyphs follow shade changes even before the map library activates.
    new MutationObserver(function() {
      document.querySelectorAll('#lc-app .lc-marker-icon[data-marker-type]').forEach(function(icon) { icon.outerHTML = markerSvg(icon.getAttribute('data-marker-type')); });
      cardTemplates.clear();
    }).observe(document.documentElement, {attributes:true,attributeFilter:["data-shade"]});
    readShow();
    document.querySelectorAll("[data-only]").forEach(function(button) { button.onclick = function() { setTypes([button.dataset.only], true); }; });
    var root = $("lc-show"); root.replaceChildren();
    var more = document.createElement("details"); more.id = "lc-more-services"; more.className = "lc-more";
    more.innerHTML = '<summary>More services</summary><div class="lc-chips" id="lc-more-services-choices"></div><p class="lc-small">Counts include listings labeled Location not mapped; those listings have no map pin. Regional listings load as you explore or search.</p>';
    root.appendChild(more);
    allowedTypes().forEach(function(t) {
      var wrap = document.createElement("div"), chip = document.createElement("button"), only = document.createElement("button");
      chip.type = only.type = "button"; chip.className = "lc-chip"; chip.dataset.type = t;
      chip.innerHTML = markerSvg(t) + '<span class="lc-show-label">' + esc(TYPE_NAMES[t]) + '</span><span class="lc-show-count"></span>';
      chip.onclick = function() { if (typeErrors[t] && state[t]) { delete typeErrors[t]; loadType(t); loadNeededRegions(t).catch(function() { showStatus(); }); update(); return; } state[t] = !state[t]; if (state[t]) { loadType(t); if (state.q) loadIndexes(); } writeShow(); update(); };
      only.className = "lc-linkbtn"; only.textContent = "Only"; only.setAttribute("aria-label","Show only " + TYPE_NAMES[t]); only.onclick = function() { setTypes([t],true); };
      wrap.className = "lc-show-choice"; wrap.append(chip,only); (NHFR_TYPES.indexOf(t) >= 0 ? more.querySelector(".lc-chips") : root).appendChild(wrap);
    });
    root.appendChild(more);
    Object.keys(FA_NAMES).forEach(function(k) {
      var row = document.createElement("div"), label = document.createElement("label"), check = document.createElement("input"), only = document.createElement("button");
      check.type = "checkbox"; check.checked = true; check.dataset.subtype = k; check.onchange = function() { faSub[k] = check.checked; update(); };
      label.appendChild(check); label.insertAdjacentHTML("beforeend", markerSvg(k)); label.appendChild(document.createTextNode(FA_NAMES[k])); only.type = "button"; only.className = "lc-linkbtn"; only.textContent = "Only";
      only.onclick = function() { Object.keys(faSub).forEach(function(v) { faSub[v] = v === k; }); document.querySelectorAll("[data-subtype]").forEach(function(input) { input.checked = faSub[input.dataset.subtype]; }); setTypes(["assist-local"],true); };
      row.className = "lc-fa-choice"; row.append(label,only); $("lc-assistance-options").appendChild(row);
    });
    allowedTypes().forEach(function(t) { if (state[t]) loadType(t); });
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
        if (journey !== "financial") closeHomeLookup();
        setTypes(JOURNEYS[journey], true); writeShowNow(); openList();
        el.q.placeholder = journey === "travel" ? "Destination city" : "Search a city, province or clinic name";
        el.q.setAttribute("aria-label", el.q.placeholder);
        if (journey === "financial") { openHomeLookup(); Promise.resolve(loadType("assist-local")).then(function() { if (el.lookup && el.lookup.dataset.lookup) { var select = $("lc-home-city"); if (select && !select.value) select.innerHTML = '<option value="">Choose your city or municipality</option>' + homeLookup.map(function(row) { return '<option>' + esc(row.lgu) + '</option>'; }).join(""); } }); }
        else (journey === "dialysis" ? el.near : el.q).focus();
      };
    });
    var group = document.querySelector(".lc-quick"), queued = window.lcQueuedJourney;
    if (window.lcQuickStart) group.removeEventListener("click", window.lcQuickStart, true);
    delete window.lcQuickStart; delete window.lcQueuedJourney;
    group.querySelectorAll("[aria-busy]").forEach(function(button) { button.removeAttribute("aria-busy"); });
    var pending = queued && group.querySelector('[data-journey="' + queued + '"]');
    if (pending) pending.click();
  }
  function cardNextSteps(c) {
    var notes = {hospitals:"Call ahead to confirm the department, referral requirements, appointment and available services.",laboratories:"Call ahead to confirm the requested tests, preparation, sample requirements and fees.",blood:"Call ahead to confirm the requested blood service, referral and requirements.",ambulance:"Call the provider to confirm coverage, availability and arrangements. This directory does not dispatch an ambulance.",tbdots:"Contact the center about TB screening, treatment and PhilHealth requirements before traveling.",hd:"Confirm the schedule and shift. Ask about hepatitis results, latest labs, your dialysis prescription, and PhilHealth or HMO requirements.",pd:"Ask about PD training, supplies, follow-up, and the documents needed for enrollment. Confirm the contracted package and coverage.",kt:"TB checks are part of transplant evaluation. Ask about nearby TB-DOTS screening and treatment. Ask about referral and work-up documents and the PhilHealth contract. Confirm the coordinator’s contact and appointment process.",yakap:"Contact the clinic about registration steps and available services. Bring identification and ask which registration documents are required.",gamot:"Confirm dispensing requirements and medicine availability. Ask which ID and prescription to bring.","assist-local":"Confirm requirements and residency rules before traveling. Requirements: " + (c.requirements || c.req || "Not published. Ask the office which documents to bring.")};
    return '<section class="lc-grp lc-before"><h3><span aria-hidden="true">✓</span> Before you go</h3><ul>' + services(c).map(function(t) { return '<li>' + esc(notes[t]) + '</li>'; }).join("") + '</ul></section><div class="lc-tools" data-center="' + esc(c.id) + '"><button type="button" class="lc-btn" data-act="save-primary">Save as Primary</button><button type="button" class="lc-btn" data-act="save-backup">Save as Backup</button><button type="button" class="lc-linkbtn" data-act="connected">Connected help / Near this center</button></div>';
  }
  function shareCenter(c) {
    var url = new URL(location.href); url.searchParams.set("c",c.id); url.searchParams.delete("card");
    url.searchParams.set("show",Array.from(new Set(allowedTypes().filter(function(t) { return state[t]; }).concat(services(c)))).join(","));
    var payload = {title:displayName(c),url:url.href};
    if (navigator.share) { try { Promise.resolve(navigator.share(payload)).catch(function(error) { if (error.name !== "AbortError") copy(payload.url,"Link copied"); }); } catch (e) { copy(payload.url,"Link copied"); } }
    else copy(payload.url,"Link copied");
  }
  var savedCenters = (function() { try { var value = JSON.parse(localStorage.getItem("rcm-locator-centers")); return value && typeof value === "object" && !Array.isArray(value) ? value : {}; } catch (e) { return {}; } })();
  function saveCenter(role,c) {
    savedCenters[role] = {id:c.id,n:displayName(c),precision:located(c) ? isPrecise(c) ? "Precisely located." : "Approximate location. Confirm the address before traveling." : "Location: Not published.",phone:(contacts(c).phones[0] || [])[1] || null,directions:dirLinks(c)[0][1]};
    try { localStorage.setItem("rcm-locator-centers",JSON.stringify(savedCenters)); toast("Saved as " + role); } catch (e) { toast("Saved for this visit. Device storage is unavailable."); }
    paintSaved();
  }
  function paintSaved() {
    var slot = $("lc-saved"); if (!slot) return;
    slot.innerHTML = ["primary","backup"].filter(function(role) { return savedCenters[role] && typeof savedCenters[role].n === "string"; }).map(function(role) {
      var c = savedCenters[role];
      return '<p><b>' + (role === "primary" ? "Primary" : "Backup") + ': ' + esc(c.n) + '</b></p><p>' + esc(c.precision || 'Location precision: Not published.') + '</p><div class="lc-acts">' + (c.phone ? '<a class="lc-act lc-call" href="tel:' + esc(phoneValue(c.phone,c)[1]) + '">Call</a>' : '<span>Call: Not published.</span>') + (/^https:\/\//.test(c.directions || "") ? '<a class="lc-dir lc-directions" href="' + esc(c.directions) + '" target="_blank" rel="noopener">Directions</a>' : '') + '</div>';
    }).join("") || '<p>No centers saved on this device.</p>';
  }
  var listMemory = null;
  function rememberList() {
    listMemory = {scrollTop:listScroll.scrollTop,q:state.q,region:state.region,prov:state.prov,muni:state.muni,sector:state.sector,year:state.year,prec:state.prec,show:allowedTypes().filter(function(t) { return state[t]; })};
    history.replaceState(Object.assign({},history.state,{lcList:listMemory}),"",location.href);
  }
  function restoreList() {
    if (listMemory) { listScroll.scrollTop = listMemory.scrollTop; renderWindow(true); }
  }
  var PROGRAM_URLS = {yakap:"https://www.philhealth.gov.ph/yakap/",gamot:"https://www.philhealth.gov.ph/circulars/2025/PC2025-0013.pdf",tbdots:"https://www.philhealth.gov.ph/benefits/","assist-local":"https://aics.dswd.gov.ph/services/",hd:"https://www.philhealth.gov.ph/benefits/",pd:"https://www.philhealth.gov.ph/benefits/",kt:"https://www.philhealth.gov.ph/benefits/"};
  function publicContacts(c) {
    if (!c.public_contact_source_url || !c.public_contact_source_name || /google|maps\.app|goo\.gl/i.test(c.public_contact_source_url + c.public_contact_source_name)) return "";
    return '<div class="lc-public-contacts">' + (c.public_website ? safeLink(c.public_website,"Website or social page") : "") + (c.public_phone ? '<p>Additional phone: ' + phoneHtml(phoneValue(c.public_phone,c)) + '</p>' : '') + (c.public_email ? '<p>Additional email: ' + esc(c.public_email) + '</p>' : '') + '<p>Contact source: ' + safeLink(c.public_contact_source_url,c.public_contact_source_name) + '</p></div>';
  }
  // Calendar-only parsing avoids locale ambiguity and daylight-saving boundary errors.
  function listedDate(value) {
    var text = String(value || "").trim(), m, y, month, day;
    if ((m = /^(\d{4})-(\d{2})-(\d{2})(?:T.*)?$/.exec(text))) { y=+m[1]; month=+m[2]; day=+m[3]; }
    else if ((m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(text))) { y=+m[3]; month=+m[1]; day=+m[2]; }
    else return null;
    var date = new Date(Date.UTC(y,month-1,day));
    return date.getUTCFullYear() === y && date.getUTCMonth() === month-1 && date.getUTCDate() === day ? date : null;
  }
  function listedStatus(expiry, today) {
    var end = listedDate(expiry), now = today || new Date();
    var current = typeof now === "string" ? listedDate(now) : new Date(Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()));
    var days = end && current ? (end-current)/86400000 : null;
    return {date:end ? end.toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric",timeZone:"UTC"}) : String(expiry || ""), expired:days !== null && days < 0, due:days !== null && days >= 0 && days <= 60};
  }
  var confirmationSerial = 0;
  function confirmationChip(c, label, expiry, doh, today) {
    var status = listedStatus(expiry,today), meta = Object.assign({},typeMeta[c._type] || {},c._meta || {});
    var sourceDate = doh ? c.license_source_date || c.nhfr_source_date || meta.export_date || (META.nhfr || {}).export_date : c.source_date || c.list_date || meta.published || meta.as_of || (c.z ? ZMETA : META).as_of;
    var date = listedStatus(sourceDate).date || "date not published", id = "lc-confirm-" + (++confirmationSerial);
    var title = status.expired ? "Listed " + (doh ? "DOH license" : "accreditation") + " ended " + status.date : label + (status.date ? " · " + status.date : "");
    var data = contacts(c), name = esc(displayName(c));
    var actions = data.phones.map(function(t) { return '<a class="lc-btn" href="tel:' + esc(t[1]) + '" aria-label="Call ' + name + '">Call ' + esc(t[0]) + '</a>'; }).join("") + data.emails.map(function(email) { return '<a class="lc-btn" href="mailto:' + esc(email) + '" aria-label="Email ' + name + '">Email</a>'; }).join("");
    var copy = doh ? "DOH license list date: " + date + ". For DOH licensing, check with the DOH regional office. Call or email the facility to confirm its DOH license is current." : "PhilHealth publishes its compiled list about once a year (this one: " + date + "), so newer renewals may not show yet. Call or email the facility to confirm its accreditation is current. For DOH licensing, check with the DOH regional office.";
    return '<div class="lc-confirm-chip' + (status.expired ? ' lc-confirm-caution' : '') + '"><span>' + esc(title) + '</span><button type="button" class="lc-confirm-toggle" aria-expanded="false" aria-controls="' + id + '" aria-label="' + esc((status.expired ? 'Ask the facility if renewed' : "Confirm it's current") + ': ' + label + ' at ' + displayName(c)) + '">' + (status.expired ? 'Ask the facility if renewed' : "Confirm it's current") + '</button><small class="lc-renewal">' + (status.due ? esc('Renewal due ' + status.date) : '') + '</small><div class="lc-confirm-popover" id="' + id + '" role="region" aria-label="Confirm current listing" hidden><button type="button" class="lc-btn lc-confirm-close">Close<span class="lc-sr-only"> current listing information</span></button><p>' + esc(copy) + '</p><div class="lc-confirm-actions">' + actions + '</div>' + safeLink("https://www.philhealth.gov.ph/partners/providers/facilities/accredited/","PhilHealth accreditation page") + safeLink("https://nhfr.doh.gov.ph/VActivefacilitiesList","DOH NHFR page") + '</div></div>';
  }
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
    if (e.key !== 'Escape') return;
    var toggle = document.querySelector('.lc-confirm-toggle[aria-expanded="true"]');
    if (toggle) { closeConfirmation(toggle.closest('.lc-confirm-chip'),true); e.preventDefault(); e.stopImmediatePropagation(); }
  },true);
  document.addEventListener('focusin',function(e) {
    document.querySelectorAll('.lc-confirm-toggle[aria-expanded="true"]').forEach(function(button) { if (!button.closest('.lc-confirm-chip').contains(e.target)) closeConfirmation(button.closest('.lc-confirm-chip'),false); });
  });
  function licenseHtml(c) {
    if (c._type === "assist-local") return "";
    var licensed = c.doh_licensed === true || c.license_label === "DOH-licensed (NHFR)";
    var covered = services(c).some(function(t) { return /^(hd|pd|kt|hospitals|laboratories|blood|ambulance)$/.test(t); });
    var doh = !covered ? "" : licensed ? confirmationChip(c,"DOH-licensed (NHFR) · DOH license · License validity (as published)",c.license_validity,true) : '<p>DOH license: Not listed in this extract</p>';
    var ph = c.philhealth_accredited === false || NHFR_TYPES.indexOf(c._type) >= 0 ? '<p>PhilHealth accreditation not listed</p>' : confirmationChip(c,c.z ? zLabel(c) : "PhilHealth-accredited" + (c._type ? ' · ' + TYPE_NAMES[c._type] : ''),c.accredited_until || (!c._type ? c.a : ''),false);
    return '<div class="lc-license">' + doh + ph + '</div>';
  }
  function optionalCard(c) { return editorialCard(c); }
  function sectionHtml(title, icon, body, cls) {
    return body ? '<section class="lc-grp ' + (cls || '') + '"><h3><span aria-hidden="true">' + icon + '</span> ' + title + '</h3>' + body + '</section>' : '';
  }
  function facilityType(c) { return c._type === "assist-local" ? c._sub || "assist-local" : services(c)[0] || "hd"; }
  function editorialHeader(c) {
    var type = facilityType(c); if (type === "hd" && c.g === "G") type = "hd-public"; var color = "var(--lc-marker-" + (markerColors[type] ? type : "hd") + ")";
    return '<header class="lc-facility-header" style="--lc-type-color:' + color + '">' + markerSvg(type) + '<div><h2 class="lc-cn">' + esc(displayName(c)) + '</h2><p class="lc-locality">' + esc([c.m || c.c,c.r].filter(Boolean).join(' · ')) + '</p><div class="lc-badges">' + badgesHtml(c) + '</div>' + licenseHtml(c) + '</div></header>';
  }
  function editorialCard(c) {
    var data = contacts(c), meta = Object.assign({},typeMeta[c._type] || {},c._meta || {});
    var descriptions = {hd:'In-center hemodialysis treatment.',pd:'Peritoneal dialysis training, supplies and follow-up.',kt:'Kidney transplant evaluation and care.',yakap:'YAKAP: primary care consultations, covered tests and referrals.',gamot:'GAMOT: covered outpatient medicines; confirm stock and dispensing requirements.',tbdots:'TB-DOTS: tuberculosis screening and treatment.',hospitals:'Hospital care; confirm the department and available services.',laboratories:'Clinical laboratory testing; confirm the requested tests and preparation.',blood:'Blood services; confirm availability and referral requirements.',ambulance:'Ambulance services; contact the provider to arrange transport.', 'assist-local':'Medical assistance; confirm eligibility, residency rules and required documents.'};
    var precision = !located(c) ? 'Location not mapped' : buildingPin(c) ? 'Exact' : c.q === 'street' ? 'Street' : c.q === 'barangay' ? 'Barangay center' : 'Town center';
    var contact = data.phones.map(function(t) { return '<p>' + phoneHtml(t) + '</p>'; }).join('') + data.emails.map(function(value) { return '<p>' + esc(value) + '</p>'; }).join('');
    if (!data.phones.length && !(c.t || []).length && !c.phone && !c._pending) contact = '<p>Phone not published - use email or visit</p>' + contact;
    var facts = [['Ownership',c.ownership || (c.sector === 'P' || c.g === 'P' ? 'Private' : c.sector === 'G' || c.g === 'G' ? 'Government' : c.sector)],['Bed capacity (as published)',c.bed_capacity],['Hours',c.hours],['Facility category',c.category || c.facility_type]];
    var programs = services(c).map(function(t) { return '<p>' + esc(descriptions[t] || TYPE_NAMES[t]) + '</p>'; }).join('') + facts.filter(function(f) { return f[1]; }).map(function(f) { return '<p>' + f[0] + ': ' + esc(f[1]) + '</p>'; }).join('');
    programs += services(c).filter(function(t) { return PROGRAM_URLS[t]; }).map(function(t) { return '<p>' + safeLink(PROGRAM_URLS[t], 'Program information · ' + TYPE_NAMES[t]) + '</p>'; }).join('');
    if (c.z) programs += '<p>' + esc(zNote(c)) + '</p>';
    if (c._type === 'assist-local') programs += '<p>' + esc(c.service_confirmed ? 'Published medical-assistance service.' : 'Office contact — assistance unconfirmed.') + '</p><p>Residency rules: ' + esc(c.eligibility || c.elig || 'Confirm eligibility with the office.') + '</p>';
    if (c._type === 'assist-local') {
      programs += '<p>Assistance programs may pause during election periods. Call ahead.</p>' + (c.service_url || c.svc_url || c.charter_url ? safeLink(c.service_url || c.svc_url || c.charter_url,'Service information') : '');
      var cities = homeLookup.length ? homeLookup.map(function(row) { return row.lgu; }) : uniq(EVERY.filter(function(v) { return v._type === 'assist-local'; }),'m');
      programs += '<label for="lc-home-city">Choose your city or municipality</label><select class="lc-sel" id="lc-home-city"><option value="">Choose your city or municipality</option>' + cities.map(function(city) { return '<option>' + esc(city) + '</option>'; }).join('') + '</select><div id="lc-home-results"></div>';
    }
    var source = c.source_url || meta.source_url || (c.z && ZMETA ? ZMETA.source : !c._type ? META.source : '');
    var dates = [meta.published || meta.export_date,meta.extracted || meta.export_date,c.checked].filter(Boolean).join(' · ');
    var provenance = (source ? safeLink(source,meta.source_name || meta.source || (c._type ? 'Published facility list' : 'PhilHealth list')) : '') + (dates ? ' · ' + esc(dates) : !c._type ? esc(c.z ? zSourceLine() : sourceLine()) : '');
    provenance += [c.source_page ? 'Page: ' + c.source_page : '',c.source_record || c.source_number || c.source_row ? 'Entry: ' + (c.source_record || c.source_number || c.source_row) : ''].filter(Boolean).map(function(v) { return '<p>' + esc(v) + '</p>'; }).join('');
    return '<div class="lc-cardtop"><button type="button" class="lc-back" data-act="back">✕ Close details</button></div>' + editorialHeader(c) + panelActions(c) +
      '<section data-detail-id="' + esc(c.id) + '" class="lc-published-details"' + (c._type ? ' style="height:560px;overflow:auto;contain:layout"' : '') + '>' +
      sectionHtml('Address','⌖','<p class="lc-addr">' + esc(directionsAddress(c)) + '</p><span class="lc-precision-chip">' + precision + '</span>' + approximateExplanation(c) + '<p class="lc-prec">' + esc(precText(c)) + '</p>' + exactAddressRequest(c)) +
      (c._pending ? '<p role="status">Loading details</p>' : '') + sectionHtml('Contact','☎',contact + publicContacts(c)) + sectionHtml('Services/programs','✚',programs) +
      cardNextSteps(c) + (c.k ? '<p>' + esc(c.k) + '</p>' : '') + (c.z && c.h ? '<div class="lc-hospital-context" id="lc-hospital-context"></div>' : '') +
      '<div class="lc-expanded-context"></div>' + sectionHtml('Source & date','◷',provenance ? 'Published: ' + provenance : '', 'lc-src') + sectionHtml('Report a correction','✎','<a class="lc-btn" aria-label="Report a correction for ' + esc(displayName(c)) + '" href="' + esc(reportHref(c)) + '">Report a correction</a>') + '</section>';
  }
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
  function fmtDate(iso) {
    var p = iso.split("-");
    return MONTHS[+p[1] - 1] + " " + (+p[2]) + ", " + p[0];
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fold(s) {
    return String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
      .replace(/[^a-z0-9]+/g, " ").trim();
  }
  var acronyms = new Set("JRRMMC PGH NKTI DOH LGU RHU PHIC HD PD CKD ESRD II III IV OPC FMC BBR PCI RCI BDC DCI DMC SJDM UST UP CPU SPH YAKAP GAMOT NCR BARMM ARMM CHO MHO BHS BHC TB PHO PNP DSWD PCSO MSWDO CSWDO".split(" "));
  function displayName(c) {
    if (c._name) return c._name;
    var name = String(c.display_name || c.n || "").replace(/\s*\/\s*/g, " / ");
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
  function num(n) { return n.toLocaleString("en-US"); }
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
  function address(c) {
    if (c.va) return c.va;
    var parts = [c.s, c.m];
    if (fold(c.p) !== fold(c.m) && fold(c.p) !== "city of " + fold(c.m)) parts.push(c.p);   // Marikina City, Marikina City
    return parts.filter(Boolean).join(", ");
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
  function accText(c) {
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
    if (c.label && /^Location from /.test(c.label)) return c.label + ". Call ahead to confirm.";
    var label = c.source_kind === "nhfr" ? "the DOH Health Facility Registry" :
      c.source_kind === "osm" ? "OpenStreetMap" :
      c.source_kind === "center-confirmed" ? (c.label || "the center, confirmed by phone") : c.label;
    return "Location from " + label + " (checked " + c.checked + "). Call ahead to confirm.";
  }
  function overrideLocationHtml(c) {
    var text = overrideLocation(c);
    return text ? '<p class="lc-location-source">' + esc(text) + '</p>' : "";
  }
  function precText(c) {
    if (!located(c)) return "Location not mapped";
    if (c.q === "barangay") return "Approximate: barangay center. Call ahead to confirm the address.";
    if (c.source_kind) return overrideLocation(c);
    var w = noun(c);
    switch (c.q) {
      case "facility": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + " itself." : "Location: mapped at the " + w + " itself.";
      case "building": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + "’s building." : "Location: mapped at the " + w + "’s building.";
      case "street": return "Approximate location: on the " + w + "’s street. Call ahead to confirm the address.";
      case "barangay": return "Approximate: barangay center. Call ahead to confirm the address.";
      case "city_center": return "Approximate location: city or town center" + (c.ps === "city hall" ? " (city or municipal hall)" : "") + ". Call ahead to confirm the address.";
      default: return "Approximate location: somewhere in the city or municipality, not the " + w + ". Call ahead to confirm the address.";
    }
  }
  function monthYear(iso) { var p = iso.split("-"); return MONTHS[+p[1] - 1] + " " + p[0]; }
  function sourceLine() {
    return "Source: PhilHealth accredited list as of " + fmtDate(META.as_of) + " · checked " + fmtDate(META.checked) + ".";
  }

  // directions: search by name and address; only facility, building or verified points also pass coordinates
  function dirLinks(c) {
    var label = displayName(c), addr = directionsAddress(c);
    var withCoords = buildingPin(c), ll = c.y + "," + c.x;
    return [["Google Maps", "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(withCoords ? ll : label + ", " + addr)],
      ["Apple Maps", "https://maps.apple.com/?q=" + encodeURIComponent(label) + "&address=" + encodeURIComponent(addr) + (withCoords ? "&ll=" + encodeURIComponent(ll) : "")],
      ["Waze", "https://waze.com/ul?" + (withCoords ? "ll=" + encodeURIComponent(ll) : "q=" + encodeURIComponent(label + ", " + addr)) + "&navigate=yes"]];
  }
  function buildingPin(c) { return located(c) && !!PRECISE[c.q]; }
  function directionsAddress(c) {
    var base = String(c.va || c._publishedAddress || [c.s, c.barangay].filter(Boolean).join(", ")).replace(/[\s,;]+$/, "");
    return [c.m || c.c, c.p].reduce(function(acc, v) { return v && acc.toLowerCase().indexOf(String(v).toLowerCase()) < 0 ? acc + (acc ? ", " : "") + v : acc; }, base);
  }
  function phoneValue(raw, c, dial) {
    var original = String(raw || ""), local = original.match(/\s*(?:loc(?:al)?\.?|ext\.?|x)\s*[:.]?\s*(\d+(?:\s*[/,]\s*\d+)*)\s*$/i);
    var main = local ? original.slice(0,local.index).trim() : original;
    var normalized = window.normalizePhone ? window.normalizePhone(main, c.m || c.c, c.p) : {display:main, original:main};
    var suffix = local ? ' · ' + (/[/,]/.test(local[1]) ? 'locals ' : 'local ') + local[1].replace(/\s*[/,]\s*/g, ', ') : '';
    return [normalized.display + suffix, normalized.tel || String(local ? main : dial || main).replace(/[^+0-9]/g, ""), original];
  }
  function phoneHtml(t) {
    return '<span title="' + esc(t[2] || t[0]) + '">' + esc(t[0]) + '</span>' + (t[2] && t[2] !== t[0] ? '<small class="lc-phone-published">Published: ' + esc(t[2]) + '</small>' : '');
  }
  function approximateExplanation(c) {
    if (!located(c) || buildingPin(c)) return "";
    var text = c.q === 'barangay' ? "Shown at the center of Barangay " + (c.barangay || c.m || c.c) + ". Many places in the provinces don't have numbered street addresses, so the map can only show the barangay. Ask for a nearby landmark when you call, or use Directions to search for the facility by name." : c.q === 'street' ? "On " + (c.s || c._publishedAddress || directionsAddress(c)) + "; the exact building isn't marked." : "Shown at the center of " + (c.m || c.c || c.p) + "; the exact location isn't published yet. Call ahead or use Directions to search for the facility by name.";
    return '<p class="lc-approx-explanation"><span aria-hidden="true">ⓘ</span> ' + esc(text) + '</p>';
  }
  function contacts(c) {
    var phones = (c.t || []).map(function(t) { return [t[0],t[1]]; });
    if (c.phone) String(c.phone).split(/\s*(?:;|\n|\/(?!\s*\d{1,4}(?:\s*[,/]|\s*$)))\s*/).forEach(function(v) { phones.push([v,v]); });
    var seen = new Set();
    phones = phones.map(function(t) { return phoneValue(t[0],c,t[1]); }).filter(function(t) { var n = String(t[1] || "").replace(/[^+0-9]/g, ""); if (!n || seen.has(n)) return false; seen.add(n); t[1] = n; return true; });
    var emails = (c.e || []).filter(function(e) { return e[1]; }).map(function(e) { return e[0]; });
    if (c.email) emails.push(c.email);
    return {phones:phones, emails:Array.from(new Set(emails)).filter(function(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); })};
  }
  function actionIcon(kind) {
    var paths = {call:'M5 3h4l2 5-3 2c2 3 3 4 6 6l2-3 5 2v4c0 2-3 3-5 2C9 19 5 15 3 8 2 6 3 3 5 3Z',directions:'m12 2 10 10-10 10L2 12Zm-5 10h9m-3-3 3 3-3 3',email:'M3 5h18v14H3Zm0 0 9 8 9-8',share:'M12 16V2m-5 5 5-5 5 5M5 12H3v10h18V12h-2'};
    return '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="' + paths[kind] + '"/></svg>';
  }
  document.addEventListener("keydown", function(e) {
    if (e.key !== "Escape") return;
    var chooser = document.querySelector(".lc-map-choice[open],.lc-more-numbers[open]");
    if (chooser) { chooser.open = false; chooser.querySelector("summary").focus(); e.preventDefault(); e.stopImmediatePropagation(); }
  }, true);
  var mapChoiceKey = "rcm-locator-maps";
  function directionsChooser(c, compact) {
    if (!directionsAddress(c) && !buildingPin(c)) return "";
    return '<details class="lc-map-choice' + (compact ? ' lc-map-compact' : '') + '"><summary class="lc-btn lc-directions" data-testid="locator-details-directions" aria-label="Directions to ' + esc(displayName(c)) + '">' + actionIcon("directions") + (compact ? '' : ' Directions') + '</summary><div class="lc-map-options">' + dirLinks(c).map(function(d) {
      return '<a class="lc-btn" data-map-choice="' + d[0] + '" href="' + esc(d[1]) + '" target="_blank" rel="noopener" aria-label="Open ' + d[0] + ' for ' + esc(displayName(c)) + '">' + d[0] + '</a>';
    }).join("") + (buildingPin(c) ? '' : '<p class="lc-small">Opens a search in your maps app for this facility; check the result before you go.</p>') + '</div></details>';
  }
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

  function contactBlock(c) {
    var lines = [displayName(c), address(c)];
    var ph = contacts(c).phones.map(function (t) { return t[0]; });
    if (ph.length) lines.push("Phone: " + ph.join(" / "));
    var em = (c.e || []).map(function (e) { return e[0]; });
    if (em.length) lines.push("Email: " + em.join(" / "));
    if (c.philhealth_accredited === false) { lines.push("DOH-licensed; PhilHealth accreditation not listed", SITE + "?c=" + c.id); return lines.join("\n"); }
    if (c.z) {
      lines.push(zLabel(c) + " (PhilHealth list as of " + fmtDate(ZMETA.as_of) + "). Ask for the Z Benefits coordinator.");
      lines.push(SITE + "?c=" + c.id);
      return lines.join("\n");
    }
    if (c.philhealth_accredited === false) { lines.push("DOH-licensed; PhilHealth accreditation not listed", SITE + "?c=" + c.id); return lines.join("\n"); }
    lines.push(c.a < today
      ? "PhilHealth-accredited freestanding dialysis clinic, listed through " + fmtDate(c.a) + "; renewal not yet shown (PhilHealth list as of " + fmtDate(META.as_of) + ")"
      : "PhilHealth-accredited freestanding dialysis clinic until " + fmtDate(c.a) + " (PhilHealth list as of " + fmtDate(META.as_of) + ")");
    lines.push(SITE + "?c=" + c.id);
    return lines.join("\n");
  }

  function exactAddressHref(c) {
    var office = c._type === "assist-local", place = office ? "office" : "center";
    var clean = function(value) { return String(value || "").replace(/[\r\n]+/g, " "); };
    var body = ["Help us show your exact location, so patients can get directions and travel times.",
      (office ? "Office: " : "Center: ") + clean(c.n), "ID: " + clean(c.id), "", "Please send:",
      "Full street address (building, floor or unit, street, barangay, city or municipality, province)",
      "A Google Maps link or plus code for the entrance", "The PhilHealth accreditation number",
      "Main phone number and clinic hours (optional)", "Your name and role at the " + place, "",
      "We confirm every update by calling your published number before it appears on the map."].join("\r\n");
    return "mailto:" + "admin@renalcarematters.com" + "?subject=" + encodeURIComponent("Exact location: " + clean(c.n) + " (" + clean(c.id) + ")") + "&body=" + encodeURIComponent(body);
  }
  function findDetailRecord(id) {
    for (var i = 0; i < EVERY.length; i++) {
      if (EVERY[i].id === id) return EVERY[i];
      var member = (EVERY[i]._optional || []).find(function(record) { return record.id === id; });
      if (member) return member;
    }
    return BYID[id];
  }
  function exactAddressRequest(c) {
    if (isPrecise(c) || (!/^(yakap|gamot|tbdots)$/.test(c._type) && (typeof c.x !== "number" || typeof c.y !== "number"))) return "";
    return '<div class="lc-exact-request"><p>Is this your ' + (c._type === "assist-local" ? 'office' : 'center') + '? Help us show your exact location, so patients can get directions and travel times.</p><button type="button" class="lc-btn" data-exact-address="' + esc(c.id) + '">Send your exact address</button></div>';
  }
  document.addEventListener("click", function(e) {
    var button = e.target.closest("[data-exact-address]");
    if (!button) return;
    var c = findDetailRecord(button.dataset.exactAddress);
    if (c) window.location.href = exactAddressHref(c);
  });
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
    ].join("\n");
    return "mailto:" + CFG.report + "?subject=" + encodeURIComponent("Wrong details: " + c.n + " (" + c.id + ")") +
      "&body=" + encodeURIComponent(body);
  }

  // ── search ─────────────────────────────────────────────────────────────────────────────────────────────────
  var ALIASES = [
    [/\bqc\b/g, "quezon city"], [/\bmetro manila\b/g, "ncr"], [/\bbaliuag\b/g, "baliwag"], [/\bsta\b/g, "santa"],
    [/\bsto\b/g, "santo"], [/\bgensan\b/g, "general santos"], [/\bcdo\b/g, "cagayan de oro"], [/\bpob\b/g, "poblacion"],
    [/\bbrgy\b/g, "barangay"], [/\bstreet\b/g, "st"], [/\bavenue\b/g, "ave"]
  ];
  function expand(s) {
    s = " " + fold(s) + " ";
    ALIASES.forEach(function (a) { s = s.replace(a[0], a[1]); });
    return s.replace(/\s+/g, " ").trim();
  }
  function hay(c) {
    var h = expand([c.n, displayName(c), c.s, c.m, c.p, c.r, c.barangay, c.zip, (c.old_names || []).join(" ")].join(" "));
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
    options(el.prov, uniq(inReg, "p").sort(), "All provinces and cities");
    state.prov = el.prov.value;
    var inProv = inReg.filter(function (c) { return !state.prov || fold(c.p) === fold(state.prov); });
    options(el.muni, state.prov || state.region ? uniq(inProv, "m").sort() : [], state.prov || state.region ? "All cities and municipalities" : "Choose a region or province first");
    state.muni = el.muni.value;
  }

  function matches(c, tokens, hidden) {
    if (!hidden && !services(c).some(function(t) { return state[t]; })) return false;
    if (c._malasakit && !faSub.malasakit && services(c).filter(function(t) { return t !== "assist-local" && state[t]; }).length === 0) return false;
    if (c._type === "assist-local" && !faSub[c._sub]) return false;
    if (state.region && regionKey(c.r) !== regionKey(state.region)) return false;
    if (state.prov && fold(c.p) !== fold(state.prov)) return false;
    if (state.muni && fold(c.m) !== fold(state.muni)) return false;
    if (!el.sector.disabled && state.sector && c.g && c.g !== state.sector) return false;
    if (state.hd && state.year && services(c).indexOf("hd") >= 0 && (c.a || "").slice(0, 4) !== state.year) return false;
    if (state.prec === "exact" && !isPrecise(c)) return false;
    var text = geographicNames.has(tokens.join(" ")) ? " " + expand([c.m,c.c,c.p,c.r,expand(c.barangay) === tokens.join(" ") ? c.barangay : "",c.zip].join(" ")) : c._h + " " + expand(typeof searchAddresses === "undefined" ? "" : searchAddresses[c.id] || "");
    for (var i = 0; i < tokens.length; i++) if (text.indexOf(" " + tokens[i]) < 0) return false;
    return true;
  }

  function locationRank(c, tokens) {
    if (!tokens.length) return 2;
    function contains(values) { var text = " " + expand(values.filter(Boolean).join(" ")); return tokens.every(function(t) { return text.indexOf(" " + t) >= 0; }); }
    return contains([c.m,c.c,c.p]) ? 0 : contains([c.r]) ? 1 : 2;
  }
  function compute() {
    var tokens = expand(state.q).split(" ").filter(Boolean);
    var res = EVERY.filter(function (c) { return matches(c, tokens) && (c._type !== "assist-local" || located(c)); });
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
    }
    if ((state.areaOnly || phoneMq.matches) && map && mapReady) {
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
  var rowHeight = 72, overscan = Math.ceil(192 / rowHeight), listStart = -1, listEnd = -1;
  var listScroll = el.list.parentElement, scrollViewport = listScroll.clientHeight;
  function renderWindow(force) {
    var res = state.results, start = Math.max(0, rowAt(listScroll.scrollTop) - overscan);
    var end = Math.min(res.length, rowAt(listScroll.scrollTop + scrollViewport) + 1 + overscan);
    if (!force && start === listStart && end === listEnd) return;
    var active = document.activeElement, focused = active && active.closest("#lc-list") ? active : null;
    // Keep a focused row mounted during pointer scrolling, without mounting intervening rows.
    var focusId = focused && focused.closest(".lc-row").dataset.id;
    var indices = []; for (var i = start; i < end; i++) indices.push(i);
    var fi = focusId ? res.findIndex(function (c) { return c.id === focusId; }) : -1;
    if (fi >= 0 && indices.indexOf(fi) < 0) indices.push(fi);
    var si = selectedIndex(); if (si >= 0 && indices.indexOf(si) < 0) indices.push(si);
    indices.sort(function (a, b) { return a - b; });
    var nodes = new Map(Array.from(el.list.children).map(function (n) { return [n.dataset.id, n]; }));
    var retained = new Set(), cursor = el.list.firstChild;
    indices.forEach(function (i) {
      var c = res[i], row = nodes.get(c.id);
      var html = rowHtml(c);
      if (!row) { var holder = document.createElement("ol"); holder.innerHTML = html; row = holder.firstChild; row._html = html; }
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
    });
    nodes.forEach(function(row) { if (!retained.has(row)) { if (row.contains(el.card)) el.panel.appendChild(el.card); row.remove(); } });
    el.list.style.height = (res.length * rowHeight) + "px";
    if (focused && document.contains(focused)) focused.focus({preventScroll: true});
    listStart = start; listEnd = end;
  }
  function revealRow(id, focus) {
    var i = state.results.findIndex(function (c) { return c.id === id; });
    if (i < 0) return;
    listScroll.scrollTop = rowTop(i); renderWindow(true);
    if (focus) { var row = el.list.querySelector('[data-id="' + id + '"] button'); if (row) row.focus({preventScroll: true}); }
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
  function rowHtml(c) {
    var name = displayName(c), phone = contacts(c).phones[0];
    return '<li class="lc-row" data-id="' + esc(c.id) + '"><button type="button" class="lc-open" data-testid="locator-tile-details" data-id="' + esc(c.id) + '">' + markerSvg(markerType(c) === "hd" && c.g === "G" ? "hd-public" : markerType(c)) + '<span class="lc-tile-copy"><span class="lc-rn">' + esc(name) + '</span><span class="lc-rm"><span class="lc-city">' + esc(displayName({n:c.m || c.c || c.p || ''})) + '</span>' + badgesHtml(c) + '</span></span></button><div class="lc-tile-actions">' + (phone ? '<a class="lc-btn" aria-label="Call ' + esc(name) + '" href="tel:' + esc(phone[1]) + '" title="' + esc(phone[0] + (phone[2] !== phone[0] ? ' · Published: ' + phone[2] : '')) + '">' + actionIcon('call') + '</a>' : '') + directionsChooser(c,true) + '</div></li>';
  }

  function renderList(note) {
    var res = state.results;
    var parts = [];
    if (state.q) parts.push("matching “" + state.q + "”");
    if (state.muni) parts.push("in " + state.muni); else if (state.prov) parts.push("in " + state.prov); else if (state.region) parts.push("in " + state.region);
    if (state.sector) parts.push(state.sector === "G" ? "government" : "private");
    if (state.nearMode && state.here && !note) parts.push("within " + NEAR_KM + " km of you");
    if (state.areaOnly) parts.push("in the map view");
    var nz = res.filter(function (c) { return c.z; }).length, nc = res.length - nz;
    var head = num(nc) + (nc === 1 ? " clinic" : " clinics") +
      (nz ? " and Z Benefits: " + num(nz) + " facilities; some offer both" : "") + (parts.length ? " " + parts.join(", ") : "");
    var unmapped = res.filter(function(c) { return !located(c); }).length;
    var countText = num(res.length) + " centers in this view" + (unmapped ? " · " + num(unmapped) + " location not mapped" : "");
    if (el.count.textContent !== countText) el.count.textContent = countText;
    el.msg.hidden = !note && res.length > 0;
    if (!res.length) {
      el.msg.innerHTML = '<p><b>No facilities match.</b> Clear the filters, or search for a nearby city or province. Use the home-city lookup for assistance offices without verified map locations.</p>' +
        '<button type="button" class="lc-btn" data-act="clear">Clear filters</button>';
    } else if (note) {
      el.msg.innerHTML = "<p>" + esc(note) + "</p>";
    }
    announce(head + (note ? ". " + note : ""));
    if (!state.selected && listScroll.scrollTop) listScroll.scrollTop = 0; renderWindow(true);
    showStatus();
  }

  function update(opts) {
    refreshRegions();
    var note = compute();
    if (state.selected && !state.results.some(function(c) { return c.id === state.selected; })) {
      closeCard(true);
      idleJob("filtered-url", function() { if (!state.selected) { var url = new URL(location.href); url.searchParams.delete("c"); history.replaceState({}, "", url.pathname + url.search); } });
    }
    renderList(note);
    scheduleMap(!!(opts && opts.keepMap));
  }

  // ── card ──────────────────────────────────────────────────────────────────────────────────────────────────
  function cardHtml(c) { return c._type ? optionalCard(c) : editorialCard(c); }

  function panelActions(c) {
    var data = contacts(c), name = esc(displayName(c));
    return '<nav class="lc-panel-actions" aria-label="Center actions" data-center="' + esc(c.id) + '" data-panel-actions="' + esc(c.id) + '">' +
      (data.phones.length ? '<a class="lc-btn lc-call" data-testid="locator-details-call" aria-label="Call ' + name + '" href="tel:' + esc(data.phones[0][1]) + '" title="' + esc(data.phones[0][0] + ' · Published: ' + data.phones[0][2]) + '">' + actionIcon("call") + ' Call</a>' : '') +
      (data.phones.length > 1 ? '<details class="lc-more-numbers"><summary class="lc-btn" aria-label="More phone numbers for ' + name + '">' + actionIcon('call') + ' More numbers</summary>' + data.phones.slice(1).map(function(t) { return '<a class="lc-btn" aria-label="Call ' + name + ' at ' + esc(t[0]) + '" href="tel:' + esc(t[1]) + '">' + phoneHtml(t) + '</a>'; }).join('') + '</details>' : '') +
      directionsChooser(c,false) + data.emails.map(function(email) { return '<a class="lc-btn" aria-label="Email ' + name + ' at ' + esc(email) + '" href="' + esc('mailto:' + email) + '">' + actionIcon("email") + ' Email</a>'; }).join('') +
      '<button type="button" class="lc-btn" data-act="share" data-testid="locator-details-share" aria-label="Share ' + name + '">' + actionIcon("share") + ' Share</button></nav>';
  }
  var detailsExpanded = false, expandFocus = null, resizeTimer = 0;
  function expandedControls() {
    return '<div class="lc-expand-tools"><button type="button" class="lc-btn" data-act="expand" aria-label="Expand details" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 3H3v5M3 3l7 7M16 21h5v-5m0 5-7-7M16 3h5v5m0-5-7 7M8 21H3v-5m0 5 7-7"/></svg> Expand</button><button type="button" class="lc-linkbtn" data-act="expand">More details</button></div>';
  }
  function finishPanelResize() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function() { app.classList.remove("lc-panel-resizing"); if (map && mapReady) { map.resize(); var c = BYID[state.selected]; if (c && located(c)) map.easeTo({center:[c.x,c.y],padding:mapPadding(),duration:reduce ? 0 : 200}); } }, reduce ? 0 : 230);
  }
  function measureSiteHeader() {
    var siteHeader = document.querySelector(".site-header");
    var height = siteHeader ? siteHeader.getBoundingClientRect().height : 56;
    document.documentElement.style.setProperty("--lc-header-height", height + "px");
  }
  function setExpanded(on, fromHistory) {
    if (!state.selected || detailsExpanded === on) return;
    detailsExpanded = on;
    syncSelectedOverlay();
    document.documentElement.classList.toggle("lc-card-link", on);
    if (on) { measureSiteHeader(); expandFocus = document.activeElement; }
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
      modal.querySelectorAll('[id]').forEach(function(node) { node.id = "expanded-" + node.id; });
      modal.querySelector('.lc-cn').id = "lc-expanded-name";
      modal.querySelectorAll('.lc-cardtop,.lc-expand-tools').forEach(function(node) { node.remove(); });
      var header = document.createElement("header"); header.className = "lc-panel-header";
      header.append(modal.querySelector('.lc-panel-close'), modal.querySelector('.lc-facility-header'));
      modal.prepend(header);
      app.appendChild(modal); $("lc-centers").inert = true; $("lc-details").inert = true; document.querySelector(".lc-mapwrap").inert = phoneMq.matches;
      el.card.hidden = true;
      modal.querySelector("button").focus();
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
    if (on) loadExpandedContext(BYID[state.selected]);
    if (window.lcSyncDrawers) window.lcSyncDrawers();
  }
  function collapseExpanded() { if (history.state && (history.state.lcExpanded || history.state.lcTile)) history.back(); else setExpanded(false); }
  function loadExpandedContext(c) {
    var types = ["yakap","gamot"].concat(state.tbdots || (c.zp || []).some(function(p) { return p.indexOf("kt") === 0; }) ? ["tbdots"] : []).concat(faEnabled ? ["assist-local"] : []);
    var related = services(c).indexOf("kt") >= 0 ? ["laboratories","blood"] : services(c).some(function(t) { return t === "hd" || t === "pd"; }) ? ["laboratories","hospitals"] : [];
    types = types.concat(related);
    Promise.all(types.map(function(type) { return Promise.resolve(loadType(type,{lng:c.x,lat:c.y})).then(function() { return NHFR_TYPES.indexOf(type) >= 0 ? loadNeededRegions(type,{lng:c.x,lat:c.y}) : null; }); })).then(function() {
      if (state.selected !== c.id) return;
      var root = $("lc-expanded-dialog") || el.card, slot = root.querySelector('.lc-expanded-context');
      if (!slot) return;
      slot.hidden = false; slot.style.display = "block";
      var records = [];
      EVERY.forEach(function(record) { records.push(record); records.push.apply(records, record._optional || []); });
      var seen = new Set();
      slot.innerHTML = '<h3><span aria-hidden="true">⌖</span> Near this center</h3><p>Transport stops appear after turning on Transport in Filters. Distances are shown only for precisely located centers.</p>' + records.filter(function(record) {
        if (record.id === c.id || seen.has(record.id) || types.indexOf(record._type) < 0) return false;
        seen.add(record.id);
        var existing = root.querySelector('[data-detail-id="' + record.id + '"]');
        if (existing && !slot.contains(existing)) return false;
        return NHFR_TYPES.indexOf(record._type) >= 0 ? located(c) && located(record) && km(c,record) <= NEAR_KM : record._type === "assist-local" ? fold(record.m) === fold(c.m) : serviceKey(record) === serviceKey(c);
      }).sort(function(a,b) { return located(c) && located(a) && located(b) ? km(c,a)-km(c,b) : 0; }).filter(function(record,i,rows) { return NHFR_TYPES.indexOf(record._type) < 0 || rows.slice(0,i).filter(function(r) { return r._type === record._type; }).length < 3; }).map(function(record) { return '<section class="lc-grp"><h3>' + (record._type === 'assist-local' || NHFR_TYPES.indexOf(record._type) >= 0 ? 'Near this center: ' : ((record.facility_id && record.facility_id === c.facility_id) || record._publishedAddress && fold(record._publishedAddress) === fold(c.s) ? 'Same facility: ' : 'Possible match: ')) + esc(TYPE_NAMES[record._type]) + '</h3>' + optionalCard(record).replace(/<div class="lc-cardtop">.*?<\/div>/, "").replace(/<label for="lc-home-city">[\s\S]*?<div id="lc-home-results"><\/div>/, "") + '</section>'; }).join("") + (faEnabled ? '<section class="lc-grp"><h3>Depends on where you live</h3><p>Assistance eligibility follows your own home city or municipality, which may differ from this center’s location.</p><button type="button" class="lc-linkbtn" data-act="home-lookup">Choose your city or municipality</button></section>' : '');
      records.filter(function(record) { return slot.querySelector('[data-detail-id="' + record.id + '"]') || serviceKey(record) === serviceKey(c); }).forEach(function(record) { hydrateDetails(record); });
      if (types.some(function(type) { return typeErrors[type]; })) slot.insertAdjacentHTML("beforeend", '<p>Some published listings could not load. Try again later.</p>');
      root.querySelectorAll(".lc-expanded-context .lc-cardtop").forEach(function(node) { node.remove(); });
      // The reserved context viewport never changes the tile geometry or scroll position.
    }).catch(function() { if (state.selected === c.id) { var slot = el.card.querySelector(".lc-expanded-context"); if (slot) slot.textContent = "Some nearby listings could not load. Close and reopen details to retry."; } });
  }

  var selectionFrame = 0, cardTemplates = new Map();
  function openCard(id, opts) {
    var started = performance.now(), c = BYID[id], opener = document.activeElement;
    if (!c) return false;
    opts = opts || {};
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
    var base = cardHtml(c) + (CFG.driveTime ? '<div class="lc-drive-slot">' + driveTimeNote(c) + '</div>' : '') + (CFG.driveTime ? '<p class="lc-drive-status">Drive-time areas: ' + (driveOn ? 'on' : 'available in Filters') + '. Estimated 30, 60, and 90 minutes by car toward precisely located centers; no ferries. Source: openrouteservice 9.10 on OpenStreetMap (ODbL).</p>' : '');
    var templateKey = base.replace(/lc-confirm-\d+/g,"lc-confirm-slot") + JSON.stringify([allowedTypes().map(function(t) { return state[t]; }), c._optional]);
    var cached = cardTemplates.get(templateKey);
    if (cached) el.card.replaceChildren(cached.content.cloneNode(true));
    else {
      el.card.innerHTML = base;
      (c._optional || []).filter(function(record) { return state[record._type] && (c._type ? state[c._type] : state.hd || c.z); }).forEach(function(record) { el.card.insertAdjacentHTML("beforeend", '<section class="lc-grp">' + optionalCard(record).replace(/<div class="lc-cardtop">.*?<\/div>/, "").replace('id="lc-cn"', '') + '</section>'); });
      // Transport layer: card extension; data is requested only after opt-in.
      // Put asynchronous viewports after all stable content and before provenance.
      el.card.insertAdjacentHTML("beforeend", (faEnabled ? '<div class="lc-fa-slot"></div>' : '') + '<div class="lc-grp lc-transport-card"></div>');
      el.card.insertAdjacentHTML("beforeend", expandedControls());
      var template = document.createElement("template");
      template.innerHTML = el.card.innerHTML;
      if (cardTemplates.size >= 12) cardTemplates.delete(cardTemplates.keys().next().value);
      cardTemplates.set(templateKey, template);
    }
    el.card.hidden = false;
    [c].concat(c._optional || []).forEach(function(record) { hydrateDetails(record); });
    renderWindow(true); measureExpanded();
    if (!opts.fromHistory) window.dispatchEvent(new CustomEvent("lc:details"));
    var h = el.list.querySelector('.lc-open[data-id="' + id + '"]');
    if (h) h.focus({ preventScroll: true });
    el.card.scrollTop = 0;
    function cardHistory() {
      if (state.selected !== id || opts.fromHistory) return;
      var cardUrl = new URL(location.href); cardUrl.searchParams.set("c", id); var url = cardUrl.pathname + cardUrl.search;
      if (replaceTileHistory || (history.state && history.state.lcTile)) history.replaceState({c:id,lcTile:true,lcList:listMemory}, "", url);
      else history.pushState({c:id,lcTile:true,lcList:listMemory}, "", url);
    }
    if (!opts.fromHistory && !replaceTileHistory && !(history.state && history.state.lcTile)) cardHistory();
    else idleJob("card-url", cardHistory);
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
      refreshMarkers(); paintDriveTime(); highlight(id, true);
      if (map && mapReady && located(c)) {
        var z = Math.min(16, opts.noFly ? map.getZoom() : Math.max(map.getZoom(), isPrecise(c) ? 15 : 13));
        var o = { center: [c.x, c.y], zoom: z, padding: padding };
        if (slow) o.duration = 350;
        if (reduce) map.jumpTo(o); else map.easeTo(o);
      }
    });
    setExpanded(true, true);
    if (opener && opener.closest("#lc-list")) expandFocus = opener;
    document.title = displayName(c) + " · Find Kidney Care";
    return true;
  }
  function closeCard(fromHistory) {
    if (!state.selected) return;
    if (!fromHistory && history.state && history.state.lcTile) { history.back(); return; }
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
    var covered = panel && !phoneMq.matches ? Math.max(0, panel.getBoundingClientRect().right - wrap.left) : 0;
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
  function markerType(c) {
    if (state["assist-local"] && c._malasakit && faSub.malasakit) return "malasakit";
    if (c._type === "assist-local") return c._sub;
    var active = services(c).filter(function(t) { return state[t]; });
    return active.indexOf("hd") >= 0 ? "hd" : active[0] || (c.z ? hasKT(c) ? "kt" : "pd" : "hd");
  }
  function geojson() {
    return {type:"FeatureCollection",features:state.results.filter(function(c) { return c.id !== state.selected && located(c); }).map(function(c) {
      var type = markerType(c), symbol = true;
      return {type:"Feature",geometry:{type:"Point",coordinates:[c.x,c.y]},properties:{id:c.id,markerType:type,g:c.g || "P",z:symbol ? 1 : 0,
        icon:symbol ? "z-" + spriteType(c) + (isPrecise(c) ? "" : "-a") : "",kt:type === "kt" ? 1 : 0,ex:isPrecise(c) ? 1 : 0}};
    })};
  }
  function zgeojson() { return {type:"FeatureCollection",features:[]}; }
  // Approved v3: original teardrops and monochrome glyphs; no external artwork requests.
  var markerColors = {"hd":"#009C9A","hd-public":"#398B39","pd":"#299FE5","kt":"#9E32A8","yakap":"#E0AC00","gamot":"#23CED1","tbdots":"#E13243","hospitals":"#0864B8","laboratories":"#59616B","blood":"#AE1551","ambulance":"#E38A00","dswd":"#4434BA","pcso":"#ED5B16","malasakit":"#ED3994","cswdo":"#774722","mayor":"#79AB79","congressional":"#7660E4","assist-local":"#774722"};
  var markerArtwork = {"hd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-p\" style=\"color:white\"><defs><linearGradient id=\"hd-private\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#009C9A\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hd-private)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#003837\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"15\" r=\".7\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"11\" cy=\"15\" r=\".7\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\" stroke=\"#003837\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-p\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M17 17V9h3a2 2 0 0 1 0 4h-3\"/></g></svg>\n","outline":"#003837"},"hd-public":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-g\" style=\"color:white\"><defs><linearGradient id=\"hd-government\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#398B39\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hd-government)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#153215\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"15\" r=\".7\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"11\" cy=\"15\" r=\".7\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\" stroke=\"#153215\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"machine-g\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"12\" height=\"16\" rx=\"2\"/><path d=\"M6 6h6v5H6zM6 19v2m6-2v2\"/><circle cx=\"7\" cy=\"15\" r=\".7\"/><circle cx=\"11\" cy=\"15\" r=\".7\"/><path d=\"M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2\"/></g></svg>\n","outline":"#153215"},"pd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"bag\" style=\"color:white\"><defs><linearGradient id=\"pd\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#299FE5\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#pd)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#0F3952\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\" stroke=\"#0F3952\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\" stroke=\"#0F3952\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"#0F3952\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\"/><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\"/><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"bag\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0\"/><rect x=\"6\" y=\"4\" width=\"12\" height=\"15\" rx=\"2\"/><path d=\"M8 12q2-2 4 0t4 0v5H8z\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#0F3952"},"kt":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"kidney\" style=\"color:white\"><defs><linearGradient id=\"transplant\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#9E32A8\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#transplant)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#39123C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"#39123C\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M14 12q6 1 4 9\" stroke=\"#39123C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M14 12q6 1 4 9\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"kidney\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M14 12q6 1 4 9\"/></g></svg>\n","outline":"#39123C"},"yakap":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"house-cross\" style=\"color:white\"><defs><linearGradient id=\"yakap\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E0AC00\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#yakap)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#513E00\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\" stroke=\"#513E00\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"5.6\" stroke=\"#513E00\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\"/><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"house-cross\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 10 10-8 10 8M5 9v12h14V9\"/><path d=\"M12 11v7m-3.5-3.5h7\" stroke-width=\"3\"/></g></svg>\n","outline":"#513E00"},"gamot":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"capsule\" style=\"color:white\"><defs><linearGradient id=\"gamot\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#23CED1\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#gamot)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#0D4A4B\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\" stroke=\"#0D4A4B\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\" stroke=\"#0D4A4B\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\"/><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\"/></g></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"capsule\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><g transform=\"rotate(42 12 12)\"><rect x=\"7\" y=\"2\" width=\"10\" height=\"20\" rx=\"5\"/><path d=\"M7 12h10M8 13h8v4a4 4 0 0 1-8 0z\" fill=\"currentColor\"/></g></g></svg>\n","outline":"#0D4A4B"},"tbdots":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"lungs\" style=\"color:white\"><defs><linearGradient id=\"tbdots\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E13243\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#tbdots)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#511218\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\" stroke=\"#511218\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"#511218\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\"/><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"lungs\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v8m0-3-4 4m4-4 4 4\"/><path d=\"M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#511218"},"hospitals":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"cross\" style=\"color:white\"><defs><linearGradient id=\"hospital\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#0864B8\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#hospital)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#032442\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"#032442\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"none\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"cross\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 3h6v6h6v6h-6v6H9v-6H3V9h6z\" fill=\"currentColor\" stroke=\"none\"/></g></svg>\n","outline":"#032442"},"laboratories":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"flask\" style=\"color:white\"><defs><linearGradient id=\"laboratory\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#59616B\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#laboratory)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#202327\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\" stroke=\"#202327\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\" stroke=\"#202327\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\"/><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"flask\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10\"/><path d=\"m8 17-2 3h12l-2-3z\" fill=\"currentColor\"/></g></svg>\n","outline":"#202327"},"blood":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"drop\" style=\"color:white\"><defs><linearGradient id=\"blood\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#AE1551\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#blood)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#3F081D\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"#3F081D\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M8 16q0 3 3 3\" stroke=\"#3F081D\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M8 16q0 3 3 3\" stroke=\"#AE1551\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"drop\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M8 16q0 3 3 3\" stroke=\"#ffffff\"/></g></svg>\n","outline":"#3F081D"},"ambulance":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ambulance\" style=\"color:white\"><defs><linearGradient id=\"ambulance\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#E38A00\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#ambulance)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#523200\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"7\" cy=\"18\" r=\"2.5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"17\" cy=\"18\" r=\"2.5\" stroke=\"#523200\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\"/><circle cx=\"7\" cy=\"18\" r=\"2.5\"/><circle cx=\"17\" cy=\"18\" r=\"2.5\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"ambulance\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5\"/><circle cx=\"7\" cy=\"18\" r=\"2.5\"/><circle cx=\"17\" cy=\"18\" r=\"2.5\"/></g></svg>\n","outline":"#523200"},"dswd":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"people\" style=\"color:white\"><defs><linearGradient id=\"dswd\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#4434BA\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#dswd)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#181343\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\" stroke=\"#181343\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\"/><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"people\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"6\" r=\"3\" fill=\"currentColor\"/><circle cx=\"4\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><circle cx=\"20\" cy=\"9\" r=\"2.3\" fill=\"currentColor\"/><path d=\"M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3\"/></g></svg>\n","outline":"#181343"},"pcso":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-rays\" style=\"color:white\"><defs><linearGradient id=\"pcso\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#ED5B16\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#pcso)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#552108\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\" stroke=\"#552108\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hand-rays\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3\"/></g></svg>\n","outline":"#552108"},"malasakit":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hands-heart\" style=\"color:white\"><defs><linearGradient id=\"malasakit\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#ED3994\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#malasakit)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#551535\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"#551535\" stroke-width=\"2.6\" paint-order=\"stroke fill\" /><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\" stroke=\"#551535\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"hands-heart\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9\"/></g></svg>\n","outline":"#551535"},"cswdo":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:white\"><defs><linearGradient id=\"cswdo\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#774722\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#cswdo)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2B1A0C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></svg>\n","outline":"#2B1A0C"},"mayor":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"city-hall\" style=\"color:white\"><defs><linearGradient id=\"mayor\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#79AB79\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#mayor)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2C3E2C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\" stroke=\"#2C3E2C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"city-hall\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7\"/></g></svg>\n","outline":"#2C3E2C"},"congressional":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"document-pin\" style=\"color:white\"><defs><linearGradient id=\"district\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#7660E4\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#district)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2A2352\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\" stroke=\"#2A2352\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\"/><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\"/><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"document-pin\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M14 2H5v20h14V7ZM14 2v6h5\"/><path d=\"M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z\"/><circle cx=\"12\" cy=\"13\" r=\".8\" fill=\"currentColor\"/></g></svg>\n","outline":"#2A2352"},"assist-local":{"pin":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:white\"><defs><linearGradient id=\"cswdo\" x2=\".2\" y2=\"1\"><stop stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\".35\" stop-color=\"white\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"black\" stop-opacity=\".24\"/></linearGradient></defs><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"none\" stroke=\"white\" stroke-width=\"1.4\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"#774722\" stroke=\"#101820\" stroke-width=\".6\"/><path d=\"M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z\" fill=\"url(#cswdo)\"/><path d=\"M4 9a8 8 0 0 1 15-3\" fill=\"none\" stroke=\"white\" stroke-opacity=\".55\" stroke-width=\".65\"/><g transform=\"translate(4.3 2.1) scale(.64)\"><g style=\"color:#2B1A0C\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\" stroke=\"#2B1A0C\" stroke-width=\"4.3\" paint-order=\"stroke fill\" /></g></g><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></g></svg>\n","glyph":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" role=\"img\" aria-label=\"person-arc\" style=\"color:#000\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M2 12a10 10 0 0 1 20 0\"/><circle cx=\"12\" cy=\"11\" r=\"3\" fill=\"currentColor\"/><path d=\"M7 22v-3a5 5 0 0 1 10 0v3Z\" fill=\"currentColor\"/></g></svg>\n","outline":"#2B1A0C"}};
  function markerSvg(type, hollow) {
    var epaper = document.documentElement.getAttribute("data-shade") === "epaper";
    var art = markerArtwork[type] || markerArtwork.hd;
    var svg = epaper ? art.glyph : art.pin;
    return svg.replace('<svg ', '<svg class="lc-marker-icon" data-marker-type="' + type + '" ').replace(/aria-label="[^"]*"/, 'aria-label="' + esc(TYPE_NAMES[type] || FA_NAMES[type] || TYPE_NAMES.hd) + '"');
  }
  function spriteType(c) {
    var types = services(c).filter(function(t) { return state[t] && /^(yakap|gamot|tbdots)$/.test(t); }).sort();
    return types.length > 1 ? "multi-" + types.join("-") : markerType(c) === "hd" && c.g === "G" ? "hd-public" : markerType(c);
  }
  function spriteSvg(type, hollow) {
    var types = type.indexOf("multi-") === 0 ? type.slice(6).split("-") : [type];
    var epaper = document.documentElement.getAttribute("data-shade") === "epaper";
    var art = markerArtwork[types[0]] || markerArtwork.hd;
    // 48px transparent hit box, 32px pin, rasterized at DPR 3. The tip is (24,48).
    var pin = epaper ? '<svg x="8" y="16" width="32" height="32" viewBox="0 0 24 24"><path d="M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z" fill="white" stroke="black" stroke-width=".7"/>' + art.glyph.replace(/<svg[^>]*>/,'<svg x="4.3" y="2.1" width="15.36" height="15.36" viewBox="0 0 24 24">') + '</svg>' : art.pin.replace('<svg ', '<svg x="8" y="16" ').replace('width="24" height="24"','width="32" height="32"');
    var badges = types.length < 2 ? '' : types.slice(1).map(function(t,i) { return markerSvg(t).replace('<svg ', '<svg x="' + (27+i*10) + '" y="12" ').replace('width="24" height="24"','width="12" height="12"'); }).join('');
    return '<svg class="lc-marker-icon" xmlns="http://www.w3.org/2000/svg" width="144" height="144" viewBox="0 0 48 48">' + pin + badges + '</svg>';
  }
  function spriteTypes(activeOnly) {
    var types = Object.keys(markerColors).concat(["multi-gamot-yakap","multi-tbdots-yakap","multi-gamot-tbdots","multi-gamot-tbdots-yakap"]);
    return !activeOnly ? types : types.filter(function(t) {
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
            if (!map.hasImage(name)) map.addImage(name, image, {pixelRatio:3}); resolve();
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
      map.addSource("clinics", { type: "geojson", data: geojson(), clusterProperties: clusterProperties, cluster: true, clusterMaxZoom: 22, clusterRadius: 44, maxzoom: 23 });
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
    add({ id: "pts", type: "circle", source: "clinics", filter: ["all", ["!", ["has", "point_count"]], ["==", ["get", "z"], 0]],
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 5, 5, 12, 7, 16, 9],
        "circle-color": ["case", ["==", ["get", "ex"], 1], ["match", ["get", "g"], "G", COLORS.G, COLORS.P], ring],
        "circle-opacity": ["case", ["==", ["get", "ex"], 1], 1, 0.92],
        "circle-stroke-color": ["case", ["==", ["get", "ex"], 1], "#ffffff", ["match", ["get", "g"], "G", COLORS.G, COLORS.P]],
        "circle-stroke-width": ["case", ["==", ["get", "ex"], 1], 2, 3]
      } });
    add({ id: "zpts", type: "symbol", source: "clinics", filter: ["all", ["!", ["has", "point_count"]], ["==", ["get", "z"], 1]],
      layout: { "icon-image": ["get", "icon"], "icon-allow-overlap": true, "icon-ignore-placement": true,
        "icon-anchor": "bottom", "icon-size": 1,
        "symbol-sort-key": ["get", "kt"] } });
    add({ id: "selected-dot", type: "circle", source: "sel", filter: ["==", ["get", "selected"], true],
      paint: { "circle-radius": 7, "circle-color": ["get", "color"], "circle-stroke-color": "#ffffff", "circle-stroke-width": 2 } });
    add({ id: "sel-pt", type: "circle", source: "sel", filter: ["==", ["get", "kind"], "pt"],
      paint: { "circle-radius": 22, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": COLORS.sel, "circle-stroke-width": 4 } });
    add({ id: "me", type: "circle", source: "me",
      paint: { "circle-radius": 8, "circle-color": "#2563eb", "circle-stroke-color": "#ffffff", "circle-stroke-width": 3 } });
    addOverlays();
    topLayers();
    highlight(state.selected || hoverId, false);
    if (state.here) setMe(state.here);
  }

  function topLayers() {
    ["sel-area", "sel-area-outline", "selected-dot", "sel-pt", "me"].forEach(function (id) { if (map.getLayer(id)) map.moveLayer(id); });
  }
  var mapTimer = 0, mapFrame = 0, sourceCache = {};
  function scheduleMap(keepMap) {
    clearTimeout(mapTimer); cancelAnimationFrame(mapFrame);
    mapTimer = setTimeout(function() { mapFrame = requestAnimationFrame(function() {
      if (keepMap) refreshMarkers(); else syncMap();
    }); }, 50);
  }
  function setSource(id, data) {
    var source = map && mapReady && map.getSource(id); if (!source) return;
    var signature = JSON.stringify(data);
    if (sourceCache[id] && sourceCache[id].source === source && sourceCache[id].signature === signature) return;
    sourceCache[id] = {source:source,signature:signature}; source.setData(data);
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
  window.RCMLocator = { financialAssistance: CFG.financialAssistance === true, map: function () { return map; }, setOverlayCredit: setOverlayCredit,
    // Hospital context extension; independent of map availability.
    onCard: function (fn) { cardCallbacks.push(fn); if (state.selected && BYID[state.selected]) fn(BYID[state.selected]); },
    onLayers: function (fn) { overlayCallbacks.push(fn); if (map && mapReady) { fn(map); topLayers(); } } };

  // Drive-time archive is registered only on opt-in, using the shared PMTiles protocol.
  var driveOn = false;
  var filterCache = {};
  function setLayerFilter(id, filter) {
    var signature = JSON.stringify(filter), layer = map.getLayer(id);
    if (!layer || filterCache[id] && filterCache[id].layer === layer && filterCache[id].signature === signature) return;
    filterCache[id] = {layer:layer,signature:signature}; map.setFilter(id, filter);
  }
  function drivePalette() {
    var shade = document.documentElement.getAttribute("data-shade");
    if (shade === "epaper") return ["#595959", "#a0a0a0", "#e5e5e5"];
    if (shade === "dim") return ["#d99625", "#ab7226", "#765431"];
    return isDark() ? ["#ffe391", "#d9a544", "#8a672e"] : ["#a65d08", "#e9a931", "#fff0b3"];
  }
  function driveTimeNote(c) {
    return driveOn && !(c._drivePrecision === "building" || c._drivePrecision === "facility") ? '<p class="lc-small lc-drive-note">Drive-time area available only for clinics with exact locations.</p>' : "";
  }
  function paintDriveTime() {
    var palette = drivePalette(), legend = $("lc-drive-legend");
    if (legend) legend.innerHTML = [30,60,90].map(function(n,i) { return '<span><i style="background:' + palette[i] + '"></i>' + n + ' min</span>'; }).join("");
    if (!map) return;
    [90,60,30].forEach(function(n) {
      var id = "drive-" + n, filter = ["all", ["==", ["get", "center_id"], state.selected || ""], ["==", ["get", "minutes"], n]];
      if (!map.getLayer(id)) return;
      setLayerFilter(id,filter); setLayerFilter(id + "-outline",filter);
      map.setPaintProperty(id,"fill-color",palette[[30,60,90].indexOf(n)]);
      map.setPaintProperty(id + "-outline","line-color",document.documentElement.getAttribute("data-shade") === "epaper" ? "#222222" : palette[[30,60,90].indexOf(n)]);
    });
  }
  function driveLayers() {
    if (!driveOn || !map.getLayer("clusters")) return;
    if (!map.getSource("drive")) map.addSource("drive",{type:"vector",url:"pmtiles://" + CFG.driveTime});
    [90,60,30].forEach(function(n) {
      var id = "drive-" + n;
      if (map.getLayer(id)) return;
      map.addLayer({id:id,type:"fill",source:"drive","source-layer":"travel",filter:["==",["get","center_id"],""],paint:{"fill-color":"#fff0b3","fill-opacity":0.48}},"clusters");
      map.addLayer({id:id + "-outline",type:"line",source:"drive","source-layer":"travel",filter:["==",["get","center_id"],""],paint:{"line-color":"#a65d08","line-width":1,"line-opacity":0.8}},"clusters");
    });
    paintDriveTime();
  }
  window.RCMLocator.onLayers(driveLayers);
  function initDriveTime() {
    $("lc-population-layers").insertAdjacentHTML("beforeend", '<div class="lc-layer"><button type="button" class="lc-chip" id="lc-drive-toggle" role="switch" aria-checked="false" aria-describedby="lc-drive-note" aria-controls="lc-drive-legend">Drive-time areas</button><p class="lc-small" id="lc-drive-note">Drive-time areas shown only for clinics with exact locations. Times are by car, without traffic.</p><div class="lc-pop-legend" id="lc-drive-legend" hidden></div></div>');
    $("lc-drive-toggle").onclick = function() {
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
  function popPalette() {
    var shade = document.documentElement.getAttribute("data-shade");
    if (shade === "epaper") return ["#f2f2f2", "#cfcfcf", "#a3a3a3", "#757575", "#404040"];
    if (isDark() && shade !== "dim") return ["#2e2548", "#453b72", "#6a5fa3", "#9e9ac8", "#d9d6ef"];
    return ["#efedf5", "#cbc9e2", "#9e9ac8", "#756bb1", "#54278f"];
  }
  function popColor() {
    var palette = popPalette(), ratio = popMode === "ratio";
    var breaks = ratio ? [70000, 100000, 150000, 250000] : [300000, 600000, 1000000, 1500000];
    var expr = ["step", ["coalesce", ["get", ratio ? "people_per_clinic" : "pop2024"], 0], palette[0]];
    breaks.forEach(function (value, i) { expr.push(value, palette[i + 1]); });
    return expr;
  }
  function popHatch() {
    var dark = isDark(), data = new Uint8Array(8 * 8 * 4);
    for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) {
      var i = (y * 8 + x) * 4, line = (x + y) % 8 < 2;
      var gray = dark ? (line ? 185 : 75) : (line ? 110 : 220);
      data[i] = data[i + 1] = data[i + 2] = gray; data[i + 3] = 255;
    }
    return { width: 8, height: 8, data: data };
  }
  function paintPopulation() {
    var legend = $("lc-pop-legend");
    if (legend) legend.innerHTML = popRanges[popMode].map(function (label, i) {
      return '<span><i style="background:' + popPalette()[i] + '"></i>' + esc(label) + '</span>';
    }).join("") + (popMode === "ratio" ? '<span><i class="lc-hatch-key"></i>No clinic listed</span>' : "");
    if ($("lc-pop-map-legend")) {
      $("lc-pop-map-legend").hidden = !popOn;
      $("lc-pop-map-ranges").innerHTML = popRanges.ratio.map(function(label,i) { return '<span><i style="background:' + popPalette()[i] + '"></i>' + esc(label) + '</span>'; }).join("") + '<span>No clinic listed: hatched</span>';
    }
    if (!map || !map.getLayer("pop-fill")) return;
    map.setPaintProperty("pop-fill", "fill-color", popColor());
    setLayerFilter("pop-fill", popMode === "ratio" ? ["!=", ["get", "hd_clinics"], 0] : null);
    map.setLayoutProperty("pop-hatch", "visibility", popMode === "ratio" ? "visible" : "none");
    map.updateImage("pop-hatch-image", popHatch());
    map.setPaintProperty("pop-outline", "line-color", isDark() ? "#b8b6c4" : "#666272");
  }
  function populationLayers() {
    if (!popOn || !map.getLayer("clusters")) return;
    if (!map.getSource("pop")) map.addSource("pop", { type: "vector", url: "pmtiles://" + CFG.population });
    if (!map.hasImage("pop-hatch-image")) map.addImage("pop-hatch-image", popHatch());
    if (!map.getLayer("pop-fill")) {
      map.addLayer({ id: "pop-fill", type: "fill", source: "pop", "source-layer": "areas",
        paint: { "fill-color": popColor(), "fill-opacity": 0.6 } }, "clusters");
      map.addLayer({ id: "pop-hatch", type: "fill", source: "pop", "source-layer": "areas",
        filter: ["==", ["get", "hd_clinics"], 0], paint: { "fill-pattern": "pop-hatch-image", "fill-opacity": 0.6 } }, "clusters");
      map.addLayer({ id: "pop-outline", type: "line", source: "pop", "source-layer": "areas",
        paint: { "line-color": "#666272", "line-width": 0.6, "line-opacity": 0.65 } }, "clusters");
    }
    paintPopulation();
  }
  window.RCMLocator.onLayers(populationLayers);
  function showPopulation(point) {
    if (!popOn || !map || !map.getLayer("pop-fill")) return;
    var markers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot", "fa-clusters", "fa-points"].filter(function (id) { return !!map.getLayer(id); });
    if (map.queryRenderedFeatures(point, { layers: markers }).length) return;
    var features = map.queryRenderedFeatures(point, { layers: ["pop-fill", "pop-hatch"] });
    if (!features.length) { announce("No population area at this point. Move the map and try again."); return; }
    var p = features[0].properties;
    var lines = [p.name, "2024 population: " + num(+p.pop2024), "Dialysis clinics (hemodialysis): " + num(+p.hd_clinics),
      +p.hd_clinics === 0 ? "No clinic listed" : "People per clinic: " + num(+p.people_per_clinic)];
    if (popPopup) popPopup.remove();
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
      showPopulation(e.point);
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

  var selectedMarker = null, selectedElement = null, selectedOverlayId = null;
  function syncSelectedOverlay() {
    var c = state.selected && BYID[state.selected];
    if (!c || !detailsExpanded || !located(c) || !map || !mapReady) {
      if (selectedMarker) selectedMarker.remove();
      selectedMarker = selectedElement = selectedOverlayId = null; return;
    }
    if (!window.maplibregl || !map.project) return;
    if (!selectedMarker) {
      selectedElement = document.createElement("div"); selectedElement.className = "lc-selected-marker"; selectedElement.setAttribute("aria-hidden","true");
      selectedMarker = new maplibregl.Marker({element:selectedElement,anchor:"bottom"}).setLngLat([c.x,c.y]).addTo(map);
    }
    var type = markerType(c), key = c.id + spriteType(c) + document.documentElement.getAttribute("data-shade");
    if (selectedOverlayId !== key) {
      selectedOverlayId = key; selectedElement.style.setProperty("--lc-pin-color",document.documentElement.getAttribute("data-shade") === "epaper" ? "#111111" : markerColors[type]);
      selectedElement.innerHTML = '<i class="lc-beacon"></i><i class="lc-beacon"></i><span class="lc-pin-turn">' + spriteSvg(spriteType(c),!isPrecise(c)) + '</span>';
      selectedMarker.setLngLat([c.x,c.y]);
    }
    var p = map.project([c.x,c.y]), padding = mapPadding();
    var visible = p.x >= (padding.left || 0) && p.y >= (padding.top || 0) && p.x <= el.map.clientWidth - (padding.right || 0) && p.y <= el.map.clientHeight - (padding.bottom || 0) && !document.hidden;
    selectedElement.hidden = !visible;
    selectedElement.classList.toggle("lc-marker-paused", !visible);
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
    if (map.getSource("sel-outline")) map.getSource("sel-outline").setData({type:"FeatureCollection",features:outline});
    topLayers();
    map.getSource("sel").setData({ type: "FeatureCollection", features: feats });
    if (map.getLayer("sel-area")) {
      var r = feats[1] ? feats[1].properties.r0 : 0;
      map.setPaintProperty("sel-area", "circle-radius", ["interpolate", ["exponential", 2], ["zoom"], 0, r, 22, r * Math.pow(2, 22)]);
    }
  }
  function setMe(p) {
    if (!map || !mapReady || !map.getSource("me")) return;
    map.getSource("me").setData({ type: "FeatureCollection", features: p ? [{ type: "Feature", geometry: { type: "Point", coordinates: [p.x, p.y] }, properties: {} }] : [] });
  }

  function syncMap() {
    if (!map || !mapReady || !map.getSource("clinics")) return;
    refreshMarkers();
    setSource("zfac", zgeojson());
    var res = state.results;
    if (state.areaOnly || !res.length) return;
    if (state.here && state.nearMode) {
      var pts = res.filter(located).slice(0, 40).map(function (c) { return [c.x, c.y]; }).concat([[state.here.x, state.here.y]]);
      fit(pts, 13);
    } else if (state.q || state.region || state.prov || state.muni) {
      fit(res.filter(located).map(function (c) { return [c.x, c.y]; }), 14);
    }
  }
  function fit(pts, maxZoom) {
    if (!pts.length) return;
    var minX = 180, minY = 90, maxX = -180, maxY = -90;
    pts.forEach(function (p) { minX = Math.min(minX, p[0]); maxX = Math.max(maxX, p[0]); minY = Math.min(minY, p[1]); maxY = Math.max(maxY, p[1]); });
    map.fitBounds([[minX, minY], [maxX, maxY]], { padding: mapPadding(), maxZoom: Math.min(16, maxZoom || 16), animate: !reduce, duration: reduce ? 0 : 700 });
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
    map.on("style.load", function () { addLayers(); setAttribution(); });
    map.on("load", function () {
      mapReady = true; mapMessage("");
      initPopulation();
      addLayers();
      if (state.selected) openCard(state.selected, { fromHistory: true });
      else syncMap();
    });
    var onZ = function (e) { return map.getLayer("zpts") && map.queryRenderedFeatures(e.point, { layers: ["zpts"] }).length > 0; };
    map.on("click", "sel-pt", function () { if (state.selected) openCard(state.selected, {noFly:true}); });
    map.on("click", "zpts", function (e) {
      var ids = [];
      map.queryRenderedFeatures(e.point, { layers: ["zpts", "pts"] }).forEach(function (f) {
        if (ids.indexOf(f.properties.id) < 0) ids.push(f.properties.id);
      });
      if (ids.length > 1) showStack(ids); else if (ids.length) openCard(ids[0], { noFly: true });
    });
    map.on("move", syncSelectedOverlay);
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
      if (onZ(e)) return;
      var ids = [];
      map.queryRenderedFeatures(e.point, { layers: ["pts"] }).forEach(function (f) {
        if (ids.indexOf(f.properties.id) < 0) ids.push(f.properties.id);
      });
      if (ids.length > 1) showStack(ids); else if (ids.length) openCard(ids[0], { noFly: true });
    });
    ["clusters", "pts", "zpts"].forEach(function (l) {
      map.on("mouseenter", l, function () { map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", l, function () { map.getCanvas().style.cursor = ""; });
    });
    map.on("movestart", function(e) { if (e.originalEvent) panelBounds = null; });
    var moveT = null;
    map.on("moveend", function () {
      if (detailsExpanded) return;
        if (!state.areaOnly && !phoneMq.matches) return;
      clearTimeout(moveT);
      moveT = setTimeout(function () { refreshRegions(); update({ keepMap: true }); }, 150);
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
    document.querySelector(".lc-intro").open = false;
    var qT = null;
    el.q.addEventListener("input", function () {
      clearTimeout(qT);
      qT = setTimeout(function () { state.q = el.q.value.trim(); loadIndexes(); if (state.selected) closeCard(); update(); }, 160);
    });
    el.q.form && el.q.form.addEventListener("submit", function (e) { e.preventDefault(); state.q = el.q.value.trim(); loadIndexes(); update(); el.listhead.focus(); });
    el.region.addEventListener("change", function () { state.region = el.region.value; refreshSelects(); update(); });
    el.prov.addEventListener("change", function () { state.prov = el.prov.value; refreshSelects(); update(); });
    el.muni.addEventListener("change", function () { state.muni = el.muni.value; update(); });
    el.sector.addEventListener("change", function () { state.sector = el.sector.value; update(); });
    el.year.addEventListener("change", function () { state.year = el.year.value; update(); });
    el.prec.addEventListener("change", function () { state.prec = el.prec.value; update(); });
    el.area.addEventListener("change", function () {
      state.areaOnly = el.area.checked;
      if (!state.areaOnly && map && mapReady) { map.getSource("clinics").setData(geojson()); map.getSource("zfac").setData(zgeojson()); }
      update({ keepMap: true });
      if (!state.areaOnly) syncMap();
    });
    el.near.addEventListener("click", function () {
      if (state.nearMode) {
        state.nearMode = false; state.here = null; el.near.setAttribute("aria-pressed", "false");
        setMe(null); update(); return;
      }
      nearMe();
    });
    el.clear.addEventListener("click", clearAll);
    el.printBtn.addEventListener("click", function () { buildPrint(); window.print(); });
    window.addEventListener("beforeprint", buildPrint);

    app.addEventListener("click", function (e) {
      var t = e.target.closest("[data-act],.lc-open");
      if (!t) return;
      if (t.classList.contains("lc-open")) { if (state.selected === t.dataset.id && detailsExpanded) collapseExpanded(); else openCard(t.dataset.id); return; }
      var owner = t.closest("[data-center]"), act = t.getAttribute("data-act"), c = findDetailRecord(owner ? owner.dataset.center : state.selected);
      if (act === "retry-details") { var retry = findDetailRecord(t.dataset.id); if (retry) hydrateDetails(retry); }
      else if (act === "tile-details") openCard(t.dataset.id);
      else if (act === "home-lookup") openHomeLookup();
      else if (act === "expand") { if (detailsExpanded) collapseExpanded(); else setExpanded(true); }
      else if (act === "collapse") collapseExpanded();
      else if (act === "back") closeCard();
      else if (act === "clear") clearAll();
      else if (act === "twin") openCard(t.getAttribute("data-id"));
      else if (act === "copy" && c) copy(contactBlock(c), "Contact details copied");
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
      var m = /[?&]c=([a-zA-Z0-9_-]+)/.exec(location.search);
      if (detailsExpanded && uiHistoryPop) {
        var kept = state.selected; setExpanded(false, true);
        var keptUrl = new URL(location.href); keptUrl.searchParams.set("c", kept); keptUrl.searchParams.delete("card");
        history.replaceState(history.state, "", keptUrl.pathname + keptUrl.search); return;
      }
      else if (m && BYID[m[1]]) openCard(m[1], { fromHistory: true }); else closeCard(true);
    });

    var siteHeader = document.querySelector(".site-header");
    measureSiteHeader();
    window.addEventListener("resize", measureSiteHeader);
    window.addEventListener("orientationchange", measureSiteHeader);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measureSiteHeader);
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
    el.q.value = ""; el.region.value = ""; el.sector.value = ""; el.year.value = ""; el.prec.value = "";
    el.prov.value = ""; el.muni.value = "";
    state.q = state.region = state.prov = state.muni = state.sector = state.year = state.prec = "";
    state.nearMode = false; state.here = null; el.near.setAttribute("aria-pressed", "false"); setMe(null);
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
    if (!$("lc-approx-about")) body.insertAdjacentHTML("beforeend", '<section id="lc-approx-about"><h3>Why some pins are approximate</h3><p>Many places do not have numbered street addresses. When an exact building location is unavailable, we show the published street, barangay center or town center. Ask for a nearby landmark when you call, or use Directions to search for the facility by name.</p></section>');
    var intro = body.querySelector(".lc-intro .w-lead");
    if (intro) intro.textContent = "Find hemodialysis, peritoneal dialysis and transplant facilities from the PhilHealth lists and the DOH National Health Facility Registry. More services adds licensed hospitals, clinical laboratories, blood service facilities and ambulance providers. Call ahead to confirm the service, coverage and address before traveling.";
    body.querySelectorAll("p").forEach(function(p) {
      if (p.textContent.indexOf("DOH-licensed transplant centers without a PhilHealth Z contract are not shown.") >= 0) p.textContent = p.textContent.replace("DOH-licensed transplant centers without a PhilHealth Z contract are not shown.", "Additional DOH-licensed NHFR transplant facilities are included, with PhilHealth accreditation or contract status listed separately.");
      if (p.textContent.indexOf("HD covers listed freestanding clinics, not all hospital units.") >= 0) p.textContent = p.textContent.replace("HD covers listed freestanding clinics, not all hospital units.", "Hemodialysis includes the PhilHealth clinic list and additional licensed NHFR dialysis facilities; coverage is not exhaustive.");
    });
    body.insertAdjacentHTML("beforeend", '<section id="lc-nhfr-source"><h3>DOH National Health Facility Registry (NHFR)</h3><p>' + safeLink("https://nhfr.doh.gov.ph/VActivefacilitiesList","Active facilities · Exported Dec 3, 2026") + '. DOH licensing and PhilHealth accreditation are separate. License validity dates are supplied values, not a separate audit of current validity. Counts include unmapped listings; these are searchable in Centers and have no map pin.</p><details class="lc-more" id="lc-water-labs"><summary>Dialysis-water testing laboratories · About list only</summary><div id="lc-water-labs-list" aria-live="polite"></div></details></section>');
    var fold = $("lc-water-labs"), loading = false;
    fold.addEventListener("toggle",function() {
      if (!fold.open || loading) return; loading = true;
      var slot = $("lc-water-labs-list"); slot.textContent = "Loading laboratories…";
      fetchJSON("/kidney-care/data/nhfr-water-labs-about.json").then(function(data) {
        var rows = Array.isArray(data) ? data : data.records || data.labs || data.entries || [];
        slot.innerHTML = '<p>Source: DOH NHFR · Exported Dec 3, 2026. Call ahead to confirm testing services and sample requirements.</p><ul>' + rows.map(function(c) { return '<li><b>' + esc(c.display_name || c.n || c.name) + '</b><p>' + esc(c.a || c.address || [c.barangay,c.c,c.p].filter(Boolean).join(", ")) + '</p><p>DOH-licensed (NHFR) · License validity (as published): ' + esc(c.license_validity || "Not published") + '</p><p>Phone: ' + (c.phone ? phoneHtml(phoneValue(c.phone,c)) : "Not published") + ' · Email: ' + esc(c.email || "Not published") + '</p></li>'; }).join("") + '</ul>';
      }).catch(function() { loading = false; slot.textContent = "The list could not load. Close and reopen to retry."; });
    });
    idleJob("nhfr-counts", function() {
      fetchJSON(CFG.nhfrCounts || "/kidney-care/data/nhfr-counts.json").then(function(data) { nhfrCounts = data.services || {}; showStatus(); }).catch(function() {});
    });
  }
  function boot(data) {
    META = data.meta;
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
      }
      else {
        el.msg.hidden = false;
        el.msg.innerHTML = "<p><b>That clinic is not on PhilHealth’s latest list</b> (" + esc(fmtDate(META.as_of)) +
          "). It may have closed, changed its name or not renewed its accreditation. Search the list below for clinics nearby.</p>";
      }
    }
    if (m && !BYID[m[1]]) {
      var nhfrActive = NHFR_TYPES.filter(function(type) { return state[type]; });
      if (/^nhfr-/.test(m[1]) && nhfrActive.length) {
        Promise.all(nhfrActive.map(function(type) { return Promise.resolve(loadType(type)).then(function() { return fetchJSON(((CFG.optional || {})[type] || {}).index || "/kidney-care/data/" + type + "/" + type + "-index.json"); }).then(function(data) {
          var row = fullRecords(data).find(function(row) { return row[0] === m[1]; });
          if (!row) return;
          var manifest = compactMeta[type], region = Object.keys(manifest.regions).find(function(key) { return key === row[5]; });
          if (!region && manifest.activation_groups) region = Object.keys(manifest.activation_groups).find(function(key) { return manifest.activation_groups[key].indexOf(row[5]) >= 0; });
          return region ? loadNeededRegions(type,null,[region]) : null;
        }); })).then(revealDirect).catch(function() { el.msg.hidden = false; el.msg.textContent = "Details could not load. Reload to retry."; });
      } else {
      var directType = /^yk-/.test(m[1]) ? "yakap" : /^gm-/.test(m[1]) ? "gamot" : /^tb-/.test(m[1]) ? "tbdots" : faEnabled ? "assist-local" : null;
      if (directType) Promise.all([loadType(directType), directType === "assist-local" ? loadNational() : Promise.resolve()]).then(revealDirect);
      else revealDirect();
      }
    } else revealDirect();
    if (!m && new URLSearchParams(location.search).has("show")) openList();
    var go = function () { startMap(); };
    var later = function () {
      if (window.requestIdleCallback) window.requestIdleCallback(go, { timeout: 1200 }); else setTimeout(go, 200);
    };
    if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  }

  var phoneReady = window.normalizePhone ? Promise.resolve() : loadScript("/assets/locator-phone.js").catch(function() { /* Published-number fallback remains available offline. */ });
  phoneDrawers();
  fetch(CFG.data).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function(data) { return phoneReady.then(function() { boot(data); }); }).catch(function () {
    el.count.textContent = "The clinic list could not load.";
    el.msg.hidden = false;
    el.msg.innerHTML = "<p>The clinic list could not load. Check your connection and reload the page, or open " +
      '<a href="' + esc(CFG.sourceUrl) + '">PhilHealth’s list</a>.</p>';
  });
})();
