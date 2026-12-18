/* Hotels & landmarks layer, place search (streets and landmarks) and "Places to stay nearby" on center cards.
   Data: OpenStreetMap (ODbL) via tools/locator/landmarks/build_landmarks.py. Static files only: the search runs in
   the browser against a name index shard, so typed text never leaves the device, and the map loads only the grid
   cells in view after the reader turns the layer on. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent), conf = CFG.places;
  if (!conf) return;
  var KIND = {h: ["Hotel", "lodging"], r: ["Resort", "lodging"], m: ["Motel", "lodging"], i: ["Inn or guest house", "lodging"],
    o: ["Hostel", "lodging"], a: ["Serviced apartment", "lodging"], s: ["Mall", "landmark"], c: ["Church or place of worship", "landmark"],
    u: ["University or college", "landmark"], g: ["City or town hall", "landmark"],
    t: ["Tourist attraction or museum", "landmark"], p: ["Park or plaza", "landmark"], f: ["Airport", "landmark"], x: ["Police station", "landmark"],
    q: ["Pharmacy", "pharmacy"], b: ["Bank", "money"], y: ["ATM", "money"], e: ["Supermarket or grocery", "food"], k: ["Public market", "food"],
    z: ["Parking", "parking"]};
  // [map letter, legend label, color, on by default]. Colors keep white letters at 4.5:1 or better.
  var GROUPS = {lodging: ["H", "Places to stay", "#8a4b0f", true], landmark: ["L", "Landmarks", "#5b4a8a", true],
    pharmacy: ["Rx", "Pharmacies", "#0f6b4f", false], money: ["B", "Banks & ATMs", "#1f5f99", false],
    food: ["S", "Supermarkets & markets", "#9a3412", false], parking: ["P", "Parking", "#475569", false]};
  var shown = {}; Object.keys(GROUPS).forEach(function (g) { shown[g] = GROUPS[g][3]; });
  var WHEEL = {y: "Wheelchair accessible (as mapped)", l: "Limited wheelchair access (as mapped)", n: "Not wheelchair accessible (as mapped)"};
  var reduce = matchMedia("(prefers-reduced-motion: reduce)");
  function epaper() { return document.documentElement.getAttribute("data-shade") === "epaper"; }
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function fold(s) { return String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim(); }
  var ALIAS = [[/\bst\b/g, "street"], [/\bave\b/g, "avenue"], [/\bblvd\b/g, "boulevard"], [/\brd\b/g, "road"], [/\bhwy\b/g, "highway"],
    [/\bsta\b/g, "santa"], [/\bsto\b/g, "santo"], [/\bgen\b/g, "general"], [/\bqc\b/g, "quezon city"], [/\bbrgy\b/g, "barangay"]];
  function norm(s) { s = " " + fold(s) + " "; ALIAS.forEach(function (a) { s = s.replace(a[0], a[1]); }); return s.replace(/\s+/g, " ").trim(); }
  function km(a, b) {
    var r = Math.PI / 180, dy = (b[1] - a[1]) * r, dx = (b[0] - a[0]) * r;
    var h = Math.sin(dy / 2) * Math.sin(dy / 2) + Math.cos(a[1] * r) * Math.cos(b[1] * r) * Math.sin(dx / 2) * Math.sin(dx / 2);
    return 12742 * Math.asin(Math.sqrt(h));
  }
  function dist(d) { return d < 0.05 ? "under 50 m" : d < 1 ? "about " + Math.round(d * 100) * 10 + " m" : "about " + d.toFixed(1) + " km"; }
  var cache = {};
  function get(url, signal) {
    if (!cache[url]) cache[url] = fetch(url, {signal: signal}).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .catch(function (e) { delete cache[url]; throw e; });
    return cache[url];
  }
  function snapDate(m) { return window.lcFormatDate ? window.lcFormatDate(m.snapshot.slice(0, 10)) : m.snapshot.slice(0, 10); }

  // ── place search: suggestions under the search box ─────────────────────────────────────────────
  var q = document.getElementById("lc-q"), form = q && q.closest("form"), list = null, items = [], active = -1, timer = null, searchGen = 0, chosen = null;
  function nameManifest() { return get(conf.names); }
  function shardFor(m, word) {
    for (var n = 3; n >= 2; n--) { var key = (word.slice(0, n) + "__").slice(0, n); if (m.shards.indexOf(key) >= 0) return key; }
    return null;
  }
  function search(text) {
    var tokens = norm(text).split(" ").filter(Boolean);
    if (fold(text).length < 3 || !tokens.length) return Promise.resolve([]);
    return nameManifest().then(function (m) {
      // The street name can come first ("rizal avenue manila") or after the town ("manila rizal avenue").
      var keys = []; tokens.slice(0, 2).forEach(function (t) { var k = shardFor(m, t); if (k && keys.indexOf(k) < 0) keys.push(k); });
      return Promise.all(keys.map(function (k) { return get(conf.namesDir + k + ".json"); })).then(function (shards) {
        var out = [], seen = {};
        shards.forEach(function (rows) {
          rows.forEach(function (r) {
            if (!r._n) { r._n = " " + norm(r[0]) + " "; r._h = r._n + norm(r[1]) + " "; }
            for (var i = 0; i < tokens.length; i++) if (r._h.indexOf(" " + tokens[i]) < 0) return;
            var key = r[0] + "|" + r[1] + "|" + (r[4] || ""); if (seen[key]) return; seen[key] = 1;
            // rank: name starts with the query, then whole query inside the name, then everything else
            var nq = " " + tokens.join(" ");
            r._rank = r._n.indexOf(nq) === 0 ? 0 : r._n.indexOf(nq) > 0 ? 1 : 2;
            out.push(r);
          });
        });
        out.sort(function (a, b) { return a._rank - b._rank || a[0].length - b[0].length || (a[1] < b[1] ? -1 : 1); });
        return out.slice(0, 8);
      });
    });
  }
  // Cities, municipalities and provinces (areas.json, tools/locator/landmarks/build_areas.py). Dec 18 2026 review:
  // "Davao" listed only Davao streets in other cities, so an exact place name now comes first.
  var areasP = null;
  function areaIndex() {
    if (!areasP) areasP = get(conf.areas || conf.namesDir + "areas.json").then(function (a) {
      var rows = [];
      (a.cities || []).forEach(function (c) { rows.push({t: "c", name: c[0], prov: c[1], x: c[2], y: c[3], w: c[4]}); });
      (a.provinces || []).forEach(function (p) { rows.push({t: "p", name: p[0], x: p[1], y: p[2], b: p[3], w: 1e6}); });
      rows.forEach(function (r) { r._n = norm(r.name); r._b = norm(r.name.replace(/^city of /i, "").replace(/ city$/i, "")); });
      return rows;
    }).catch(function () { areasP = null; return []; });
    return areasP;
  }
  function searchAreas(text) {
    var nq = norm(text);
    if (fold(text).length < 3) return Promise.resolve([]);
    return areaIndex().then(function (rows) {
      var hits = [];
      rows.forEach(function (r) {
        var rank = r._n === nq || r._b === nq ? 0 : r._n.indexOf(nq) === 0 || r._b.indexOf(nq) === 0 ? 1 : (" " + r._n).indexOf(" " + nq) >= 0 ? 2 : -1;
        if (rank >= 0) hits.push([rank, r]);
      });
      // exact before prefix, cities before provinces of the same rank, then bigger towns first
      hits.sort(function (a, b) { return a[0] - b[0] || (a[1].t === "c" ? 0 : 1) - (b[1].t === "c" ? 0 : 1) || b[1].w - a[1].w || a[1].name.localeCompare(b[1].name, "en", {sensitivity: "base"}); });
      return hits.slice(0, 5).map(function (h) { return h[1]; });
    });
  }
  function hideList() {
    if (!list) return;
    list.hidden = true; list.replaceChildren(); items = []; active = -1;
    q.setAttribute("aria-expanded", "false"); q.removeAttribute("aria-activedescendant");
  }
  function setActive(i) {
    items.forEach(function (n, j) { n.setAttribute("aria-selected", String(j === i)); });
    active = i;
    if (i >= 0) { q.setAttribute("aria-activedescendant", items[i].id); items[i].scrollIntoView({block: "nearest"}); }
    else q.removeAttribute("aria-activedescendant");
  }
  function render(rows, areas) {
    if (!list) return;
    list.replaceChildren(); items = []; active = -1;
    areas = areas || [];
    if (!rows.length && !areas.length) { hideList(); return; }
    if (areas.length) {
      list.appendChild(el("li", "Cities and provinces", "lc-place-head")).setAttribute("role", "presentation");
      areas.forEach(function (a) {
        var li = el("li", "", "lc-place-opt lc-area-opt"); li.id = "lc-place-a" + items.length; li.setAttribute("role", "option"); li.setAttribute("aria-selected", "false");
        var icon = el("i", a.t === "p" ? "P" : "C"); icon.setAttribute("aria-hidden", "true"); icon.style.background = a.t === "p" ? "#0e4a50" : "#1a6b72";
        var text = el("span"); text.append(el("b", a.name), el("small", a.t === "p" ? "Province · list every center in it" : ["City or municipality", a.prov].join(" · ")));
        li.append(icon, text);
        li.addEventListener("pointerdown", function (e) { e.preventDefault(); });
        li.addEventListener("click", function () { chooseArea(a); });
        list.appendChild(li); items.push(li);
      });
    }
    if (!rows.length) { list.hidden = false; q.setAttribute("aria-expanded", "true"); return; }
    list.appendChild(el("li", "Streets and places", "lc-place-head")).setAttribute("role", "presentation");
    rows.forEach(function (r, i) {
      var li = el("li", "", "lc-place-opt"); li.id = "lc-place-" + (items.length); li.setAttribute("role", "option"); li.setAttribute("aria-selected", "false");
      var kind = r[4] ? KIND[r[4]] : null;
      var icon = el("i", kind ? GROUPS[kind[1]][0] : "S"); icon.setAttribute("aria-hidden", "true");
      icon.style.background = kind ? GROUPS[kind[1]][2] : "#3d5a73";
      var text = el("span"); text.append(el("b", r[0]), el("small", [kind ? kind[0] : "Street", r[1]].filter(Boolean).join(" · ")));
      li.append(icon, text);
      li.addEventListener("pointerdown", function (e) { e.preventDefault(); });
      li.addEventListener("click", function () { choose(r); });
      list.appendChild(li); items.push(li);
    });
    list.hidden = false; q.setAttribute("aria-expanded", "true");
  }
  var quietInput = false;
  function chooseArea(a) {
    hideList();
    var map = api.map();
    if (a.t === "p") {
      // A province is a named area: the Finder's own text search lists every center in it and fits the map.
      if (chosen) { chosen = null; pin(null); }
      quietInput = true; q.value = a.name; q.dispatchEvent(new Event("input", {bubbles: true})); quietInput = false;
      return;
    }
    chosen = {x: a.x, y: a.y, label: a.name + ", " + a.prov};
    if (api.nearPlace) api.nearPlace(chosen);
    pin(chosen);
    if (map) { var v = {center: [a.x, a.y], zoom: Math.max(Math.min(map.getZoom(), 12), 11)}; if (reduce.matches || epaper()) map.jumpTo(v); else map.easeTo(v); }
  }
  function choose(r) {
    hideList();
    chosen = {x: r[2], y: r[3], label: r[0] + (r[1] ? ", " + r[1] : "")};
    if (api.nearPlace) api.nearPlace(chosen);
    pin(chosen);
    var map = api.map();
    if (map) { var o = {center: [r[2], r[3]], zoom: Math.max(map.getZoom(), r[4] ? 15 : 14)}; if (reduce.matches || epaper()) map.jumpTo(o); else map.easeTo(o); }
  }
  if (q && form) {
    form.style.position = form.style.position || "relative";
    list = el("ul", "", "lc-place-list"); list.id = "lc-place-list"; list.hidden = true;
    list.setAttribute("role", "listbox"); list.setAttribute("aria-label", "Streets and places");
    form.appendChild(list);
    q.setAttribute("role", "combobox"); q.setAttribute("aria-autocomplete", "list"); q.setAttribute("aria-controls", list.id); q.setAttribute("aria-expanded", "false");
    q.placeholder = "Search a street, landmark, city or clinic"; q.setAttribute("aria-label", q.placeholder);
    var label = form.querySelector('label[for="lc-q"]'); if (label) label.textContent = "Search clinics by name, city or province, or a street or landmark";
    q.addEventListener("input", function () {
      clearTimeout(timer); var gen = ++searchGen, text = q.value;
      if (quietInput) { hideList(); return; }
      if (chosen) { chosen = null; pin(null); }
      if (fold(text).length < 3) { hideList(); return; }
      timer = setTimeout(function () {
        Promise.all([search(text).catch(function () { return []; }), searchAreas(text).catch(function () { return []; })]).then(function (r) {
          if (gen === searchGen && document.activeElement === q) render(r[0].slice(0, r[1].length ? 6 : 8), r[1]);
        }).catch(function () { hideList(); });
      }, 180);
    });
    q.addEventListener("keydown", function (e) {
      if (!list || list.hidden || !items.length) return;
      if (e.key === "ArrowDown") { e.preventDefault(); setActive((active + 1) % items.length); }
      else if (e.key === "ArrowUp") { e.preventDefault(); setActive(active <= 0 ? items.length - 1 : active - 1); }
      else if (e.key === "Enter" && active >= 0) { e.preventDefault(); e.stopImmediatePropagation(); items[active].click(); }
      else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); hideList(); }
    });
    q.addEventListener("blur", function () { setTimeout(hideList, 120); });
    var clear = document.getElementById("lc-search-clear");
    if (clear) clear.addEventListener("click", function () { hideList(); if (chosen) { chosen = null; pin(null); } });
    window.addEventListener("rcm:locator-place-cleared", function () { chosen = null; pin(null); });
  }

  // ── map: the chosen place's pin and the Hotels & landmarks layer ───────────────────────────────
  var map = null, on = false, manifest = null, loaded = {}, features = [], toggle = null, status = null, popup = null, moveTimer = null, ctrl = null;
  var LAYERS = ["lm-clusters", "lm-cluster-count", "lm-points", "lm-labels"];
  function pin(p) {
    var m = api.map();
    if (!m || !m.getSource) return;
    var data = {type: "FeatureCollection", features: p ? [{type: "Feature", geometry: {type: "Point", coordinates: [p.x, p.y]}, properties: {}}] : []};
    if (m.getSource("place-pin")) m.getSource("place-pin").setData(data);
    else if (p && m.getLayer("clusters")) {
      m.addSource("place-pin", {type: "geojson", data: data});
      m.addLayer({id: "place-pin", type: "circle", source: "place-pin", paint: {"circle-radius": 9, "circle-color": epaper() ? "#000000" : "#c2410c",
        "circle-stroke-color": "#ffffff", "circle-stroke-width": 3}});
    }
  }
  function say(t) { if (status) status.textContent = t; }
  function credit() {
    api.setOverlayCredit("places", on && manifest ? 'Places: <a href="https://download.geofabrik.de/asia/philippines.html" target="_blank" rel="noopener">OpenStreetMap via Geofabrik</a> (' + snapDate(manifest) + ')' : null);
  }
  function cellsIn(b) {
    var c = manifest.cell, out = [];
    for (var x = Math.floor(b.getWest() / c); x <= Math.floor(b.getEast() / c); x++)
      for (var y = Math.floor(b.getSouth() / c); y <= Math.floor(b.getNorth() / c); y++) { var k = x + "_" + y; if (manifest.cells[k]) out.push(k); }
    return out;
  }
  function toFeatures(rows) {
    return rows.map(function (r) {
      return {type: "Feature", geometry: {type: "Point", coordinates: [r[2], r[3]]},
        properties: {k: r[0], g: KIND[r[0]] ? KIND[r[0]][1] : "landmark", n: r[1], l: r[4] || "", tel: r[5] || "", web: r[6] || "", wc: r[7] || ""}};
    });
  }
  function refresh() {
    if (!on || !map || !manifest) return;
    if (map.getZoom() < 11) { say("Zoom in to see places to stay and landmarks."); return; }
    var want = cellsIn(map.getBounds()).filter(function (k) { return !loaded[k]; });
    if (want.length > 12) { say("Zoom in to see places to stay and landmarks."); return; }
    if (!want.length) { say("Places ready · OpenStreetMap, " + snapDate(manifest)); return; }
    say("Loading places…");
    Promise.all(want.map(function (k) { return get(conf.landmarksDir + k + ".json").then(function (rows) { if (!loaded[k]) { loaded[k] = 1; features = features.concat(toFeatures(rows)); } }); }))
      .then(function () { if (!on) return; paintData(); say("Places ready · OpenStreetMap, " + snapDate(manifest)); })
      .catch(function () { say("Some places could not load. Move the map to retry."); });
  }
  function color(g) { return epaper() ? "#222222" : GROUPS[g][2]; }
  function visible() { return {type: "FeatureCollection", features: features.filter(function (f) { return shown[f.properties.g]; })}; }
  function paintData() { var s = map && map.getSource("landmarks"); if (s) s.setData(visible()); }
  function colorExpr() { var e = ["match", ["get", "g"]]; Object.keys(GROUPS).forEach(function (g) { e.push(g, color(g)); }); e.push(color("landmark")); return e; }
  function letterExpr() { var e = ["match", ["get", "g"]]; Object.keys(GROUPS).forEach(function (g) { e.push(g, GROUPS[g][0]); }); e.push("L"); return e; }
  function layers() {
    if (!on || !manifest || !map || !map.getLayer("clusters") || map.getSource("landmarks")) return;
    map.addSource("landmarks", {type: "geojson", data: visible(), cluster: true, clusterMaxZoom: 14, clusterRadius: 40});
    map.addLayer({id: "lm-clusters", type: "circle", source: "landmarks", minzoom: 11, filter: ["has", "point_count"],
      paint: {"circle-radius": 13, "circle-color": epaper() ? "#444444" : "#6b6f7b", "circle-opacity": 0.85, "circle-stroke-color": "#ffffff", "circle-stroke-width": 2}}, "clusters");
    map.addLayer({id: "lm-cluster-count", type: "symbol", source: "landmarks", minzoom: 11, filter: ["has", "point_count"],
      layout: {"text-field": ["get", "point_count_abbreviated"], "text-size": 10, "text-font": [CFG.basemap && CFG.basemap.font || "Noto Sans Regular"], "text-allow-overlap": true},
      paint: {"text-color": "#ffffff"}}, "clusters");
    map.addLayer({id: "lm-points", type: "circle", source: "landmarks", minzoom: 11, filter: ["!", ["has", "point_count"]],
      paint: {"circle-radius": 8, "circle-color": colorExpr(),
        "circle-stroke-color": "#ffffff", "circle-stroke-width": 2}}, "clusters");
    map.addLayer({id: "lm-labels", type: "symbol", source: "landmarks", minzoom: 11, filter: ["!", ["has", "point_count"]],
      layout: {"text-field": letterExpr(), "text-size": 9, "text-font": [CFG.basemap && CFG.basemap.font || "Noto Sans Regular"], "text-allow-overlap": true},
      paint: {"text-color": "#ffffff"}}, "clusters");
    credit();
  }
  function remove() {
    if (popup) { popup.remove(); popup = null; }
    if (!map) return;
    LAYERS.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
    if (map.getSource("landmarks")) map.removeSource("landmarks");
  }
  function popupContent(p) {
    var box = el("div", "", "lc-place-pop"), kind = KIND[p.k] ? KIND[p.k][0] : "Place";
    box.append(el("b", p.n), el("p", kind + (p.l ? " · " + p.l : ""), "lc-small"));
    if (p.wc && WHEEL[p.wc]) box.appendChild(el("p", WHEEL[p.wc]));
    if (p.tel) { var a = el("a", "Call " + p.tel); a.href = "tel:" + p.tel.replace(/[^+0-9]/g, ""); box.appendChild(el("p")).appendChild(a); }
    if (p.web) { var w = el("a", "Website"); w.href = p.web; w.target = "_blank"; w.rel = "noopener nofollow"; box.appendChild(el("p")).appendChild(w); }
    box.appendChild(el("p", "From OpenStreetMap. Confirm details, rates and accessibility directly.", "lc-small"));
    return box;
  }
  function initToggle() {
    var slot = document.getElementById("lc-places-layers");
    if (!slot || document.getElementById("lc-places-toggle")) return;
    toggle = el("button", "Hotels, landmarks & more", "lc-chip"); toggle.id = "lc-places-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false"); toggle.setAttribute("aria-controls", "lc-places-options");
    var options = el("div"); options.id = "lc-places-options"; options.hidden = true;
    var legend = el("fieldset", "", "lc-places-groups"); legend.appendChild(el("legend", "Show on the map", "lc-vh"));
    Object.keys(GROUPS).forEach(function (g) {
      var row = el("label"), box = el("input"), icon = el("i", GROUPS[g][0]);
      box.type = "checkbox"; box.checked = shown[g]; box.value = g;
      icon.style.background = GROUPS[g][2]; icon.setAttribute("aria-hidden", "true");
      box.addEventListener("change", function () { shown[g] = box.checked; paintData(); });
      row.append(box, icon, document.createTextNode(GROUPS[g][1])); legend.appendChild(row);
    });
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    options.append(legend, el("p", "From OpenStreetMap: places to stay; landmarks (malls, churches, town halls, schools, parks, airports, police); pharmacies; banks and ATMs; supermarkets and public markets; parking. Pins at zoom 11+. Wheelchair access shows only where mappers recorded it. Coverage varies; a missing place does not mean there is none. Call to confirm details.", "lc-pop-note"), status);
    var wrapper = el("div", "", "lc-layer"); wrapper.append(toggle, options); slot.appendChild(wrapper);
    toggle.addEventListener("click", function () {
      on = !on; toggle.setAttribute("aria-checked", String(on)); options.hidden = !on;
      if (ctrl) ctrl.abort();
      if (!on) { remove(); credit(); return; }
      say("Loading places…"); ctrl = new AbortController();
      get(conf.landmarks, ctrl.signal).then(function (m) { if (!on) return; manifest = m; layers(); refresh(); })
        .catch(function (e) { if (e.name !== "AbortError") say("Places could not load. Turn the layer off and on to retry."); });
    });
  }
  new MutationObserver(function () {
    if (!map) return;
    if (map.getLayer("lm-points")) map.setPaintProperty("lm-points", "circle-color", colorExpr());
    if (map.getLayer("place-pin")) map.setPaintProperty("place-pin", "circle-color", epaper() ? "#000000" : "#c2410c");
  }).observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade"]});
  window.addEventListener("rcm:popup-open", function (e) { if (e.detail !== "places" && popup) { popup.remove(); popup = null; } });
  api.onLayers(function (m) {
    map = m; initToggle(); layers(); if (chosen) pin(chosen);
    if (map._rcmPlacesWired) return;
    map._rcmPlacesWired = true;
    map.on("moveend", function () { clearTimeout(moveTimer); moveTimer = setTimeout(refresh, 200); });
    map.on("click", "lm-clusters", function (e) {
      var f = e.features[0]; if (!f) return;
      map.easeTo({center: f.geometry.coordinates, zoom: Math.min(16, map.getZoom() + 2), duration: reduce.matches || epaper() ? 0 : 300});
    });
    map.on("click", "lm-points", function (e) {
      if (!on || !e.features.length) return;
      var centers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot"].filter(function (id) { return !!map.getLayer(id); });
      if (centers.length && map.queryRenderedFeatures(e.point, {layers: centers}).length) return;
      var f = e.features[0];
      if (popup) popup.remove();
      window.dispatchEvent(new CustomEvent("rcm:popup-open", {detail: "places"}));
      popup = new window.maplibregl.Popup({maxWidth: "280px"}).setLngLat(f.geometry.coordinates).setDOMContent(popupContent(f.properties)).addTo(map);
    });
    ["lm-points", "lm-clusters"].forEach(function (id) {
      map.on("mouseenter", id, function () { map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", id, function () { map.getCanvas().style.cursor = ""; });
    });
  });

  // ── center card: places to stay nearby (precise locations only) ─────────────────────────────────
  var card = null, stays = {}, loadingStays = {};
  function nearbyStays(c) {
    return get(conf.landmarks).then(function (m) {
      manifest = manifest || m;
      var keys = {}, r = 0.03; // about 3 km either side
      [[-r, -r], [-r, r], [r, -r], [r, r], [0, 0]].forEach(function (d) {
        var k = Math.floor((c.x + d[0]) / m.cell) + "_" + Math.floor((c.y + d[1]) / m.cell); if (m.cells[k]) keys[k] = 1;
      });
      return Promise.all(Object.keys(keys).map(function (k) { return get(conf.landmarksDir + k + ".json"); }));
    }).then(function (all) {
      var rows = [];
      all.forEach(function (cell) { cell.forEach(function (row) { if (KIND[row[0]] && KIND[row[0]][1] === "lodging") { var d = km([c.x, c.y], [row[2], row[3]]); if (d <= 3) rows.push([d, row]); } }); });
      rows.sort(function (a, b) { return a[0] - b[0]; });
      return rows.slice(0, 6);
    });
  }
  function fillCard(slot) {
    slot.hidden = false; slot.replaceChildren(el("h3", "Places to stay nearby"));
    if ((card.q !== "facility" && card.q !== "building") || card.x == null || card.y == null) {
      slot.appendChild(el("p", card.x == null || card.y == null ? "No map location for this listing yet, so places to stay cannot be listed." : "Places to stay are listed only when the exact location is confirmed.", "lc-small")); return;
    }
    var have = stays[card.id];
    if (!have) {
      // Static same-origin files: load the list as soon as an exact-pin card opens (Dec 7 2026, William: no empty section).
      slot.appendChild(el("p", "Loading places to stay within 3 km…", "lc-small"));
      var c = card;
      if (!loadingStays[c.id]) {
        loadingStays[c.id] = nearbyStays(c).then(function (rows) { stays[c.id] = rows; delete loadingStays[c.id]; if (card === c) renderCard(); })
          .catch(function () {
            delete loadingStays[c.id];
            if (card !== c) return;
            document.querySelectorAll(".lc-lodging-card").forEach(function (s) {
              s.replaceChildren(el("h3", "Places to stay nearby"));
              var b = el("button", "Retry places to stay", "lc-btn"); b.type = "button";
              b.addEventListener("click", renderCard); s.append(b, el("p", "Places to stay could not load. Check your connection and try again.", "lc-small"));
            });
          });
      }
      return;
    }
    if (!have.length) slot.appendChild(el("p", "No places to stay are mapped within 3 km. Missing listings do not mean there are none.", "lc-small"));
    else {
      var ul = el("ul");
      have.forEach(function (x) {
        var r = x[1], li = el("li", r[1] + " · " + KIND[r[0]][0] + " · " + dist(x[0]));
        if (r[5]) { li.appendChild(document.createTextNode(" · ")); var a = el("a", r[5]); a.href = "tel:" + r[5].replace(/[^+0-9]/g, ""); li.appendChild(a); }
        ul.appendChild(li);
      });
      slot.appendChild(ul);
    }
    slot.appendChild(el("p", "Straight-line distances · OpenStreetMap (ODbL).", "lc-small"));
  }
  // The card exists in the side panel and, when expanded, in a dialog copy: keep both in step.
  function renderCard() { if (card) document.querySelectorAll(".lc-lodging-card").forEach(fillCard); }

  // ── center card: 5-day weather (Open-Meteo, only after the reader taps; sends the center's location, never the reader's) ──
  var WMO = {0: "Clear", 1: "Mostly clear", 2: "Partly cloudy", 3: "Cloudy", 45: "Fog", 48: "Fog", 51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
    61: "Light rain", 63: "Rain", 65: "Heavy rain", 80: "Rain showers", 81: "Heavy showers", 82: "Violent showers", 95: "Thunderstorms", 96: "Thunderstorms with hail", 99: "Thunderstorms with hail"};
  var weather = {}, PAGASA = "https://www.pagasa.dost.gov.ph/tropical-cyclone/severe-weather-bulletin";
  function day(iso) { var d = new Date(iso + "T12:00:00+08:00"); return d.toLocaleDateString("en-US", {weekday: "short", month: "short", day: "numeric", timeZone: "Asia/Manila"}); }
  function wday(iso) { return new Date(iso + "T12:00:00+08:00").toLocaleDateString("en-US", {weekday: "short", timeZone: "Asia/Manila"}); }
  function mday(iso) { return new Date(iso + "T12:00:00+08:00").toLocaleDateString("en-US", {month: "short", day: "numeric", timeZone: "Asia/Manila"}); }
  // Small weather icons (decorative; the tile's aria-label carries the words).
  var WX_SUN = '<circle cx="16" cy="16" r="6" class="wx-sun"/><g class="wx-ray" stroke-width="2.2" stroke-linecap="round"><path d="M16 3v3M16 26v3M3 16h3M26 16h3M6.8 6.8l2.1 2.1M23.1 23.1l2.1 2.1M6.8 25.2l2.1-2.1M23.1 8.9l2.1-2.1"/></g>';
  var WX_CLOUD = function (x, y, s) { return '<path transform="translate(' + x + ' ' + y + ') scale(' + s + ')" class="wx-cloud" d="M8 22h15a6 6 0 0 0 .6-12A8 8 0 0 0 8.3 12 5 5 0 0 0 8 22z"/>'; };
  function wxIcon(c) {
    var g;
    if (c === 0) g = WX_SUN;
    else if (c === 1 || c === 2) g = '<g transform="translate(-4 -5) scale(.8)">' + WX_SUN + '</g>' + WX_CLOUD(4, 5, .9);
    else if (c === 3) g = WX_CLOUD(0, 0, 1) + '';
    else if (c === 45 || c === 48) g = WX_CLOUD(0, -3, 1) + '<path class="wx-fog" d="M5 26h20M8 30h16" stroke-width="2" stroke-linecap="round"/>';
    else if (c >= 95) g = WX_CLOUD(0, -4, 1) + '<path class="wx-bolt" d="M17 19l-5 7h4l-2 6 6-8h-4l2-5z"/>';
    else if (c >= 51 && c <= 57) g = WX_CLOUD(0, -4, 1) + '<path class="wx-drop" d="M11 24v3M17 24v3M23 24v3" stroke-width="2" stroke-linecap="round"/>';
    else if (c >= 61) g = WX_CLOUD(0, -4, 1) + '<path class="wx-drop" d="M10 23l-2 5M16 23l-2 5M22 23l-2 5' + (c === 65 || c === 81 || c === 82 ? 'M13 28l-1.5 3.5M19 28l-1.5 3.5' : '') + '" stroke-width="2.2" stroke-linecap="round"/>';
    else g = WX_CLOUD(0, 0, 1);
    return '<svg viewBox="0 0 32 32" width="34" height="34">' + g + '</svg>';
  }
  function loadWeather(c) {
    var url = "https://api.open-meteo.com/v1/forecast?latitude=" + c.y.toFixed(3) + "&longitude=" + c.x.toFixed(3) +
      "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,wind_gusts_10m_max&timezone=Asia%2FManila&forecast_days=5";
    return fetch(url, {referrerPolicy: "no-referrer", credentials: "omit"}).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }
  // slot = .lc-weather-card (the open card) or .lc-weather-near (a hospital row under "Near this center", William Dec 7 2026:
  // filled only when the reader opens that row; sends the hospital's public map position, never the reader's).
  function fillWeather(slot, rec, noun) {
    rec = rec || card; noun = noun || (rec._type && !/^(hd|pd|kt)$/.test(rec._type) ? "facility" : "center");
    slot.hidden = false; var wh = el("h3"); wh.innerHTML = '<span aria-hidden="true">☀</span> Weather at this ' + noun; slot.replaceChildren(wh);
    if (rec.x == null || rec.y == null) { slot.appendChild(el("p", "No map location for this " + noun + " yet.", "lc-small")); return; }
    var w = weather[rec.id];
    if (!w) {
      // Load as soon as it is shown: only the facility's public map position is sent, never the reader's.
      slot.appendChild(el("p", "Loading the 5-day forecast…", "lc-small"));
      var c = rec; weather[c.id] = {loading: true};
      loadWeather(c).then(function (data) { weather[c.id] = data; renderWeather(); }).catch(function () { weather[c.id] = {error: true}; renderWeather(); });
      return;
    }
    if (w.loading) { slot.appendChild(el("p", "Loading the 5-day forecast…", "lc-small")); return; }
    if (w.error) {
      var b = el("button", "Retry the 5-day forecast", "lc-btn"); b.type = "button";
      b.addEventListener("click", function () { delete weather[rec.id]; renderWeather(); });
      slot.append(b, el("p", "The forecast could not be loaded. Check your connection and try again.", "lc-small")); return;
    }
    var d = w.daily || {}, row = el("ul", "", "lc-wx-row"), warn = [];
    (d.time || []).forEach(function (t, i) {
      var rain = d.precipitation_sum[i], gust = d.wind_gusts_10m_max[i], code = d.weather_code[i], pop = d.precipitation_probability_max[i];
      var hi = Math.round(d.temperature_2m_max[i]), lo = Math.round(d.temperature_2m_min[i]), what = WMO[code] || "Mixed";
      var li = el("li", "", "lc-wx-day" + (rain >= 50 || gust >= 60 ? " lc-wx-alert" : ""));
      li.setAttribute("aria-label", day(t) + ": " + what + ", " + lo + " to " + hi + " °C, rain " + (rain >= 1 ? Math.round(rain) + " mm" : "little or none") +
        (pop != null ? ", " + pop + "% chance" : "") + ", gusts up to " + Math.round(gust) + " km/h");
      var top = el("div", "", "lc-wx-when"); top.setAttribute("aria-hidden", "true");
      top.append(el("b", i === 0 ? "Today" : wday(t)), el("span", mday(t)));
      var ic = el("div", "", "lc-wx-icon"); ic.setAttribute("aria-hidden", "true"); ic.innerHTML = wxIcon(code); ic.title = what;
      var tp = el("div", "", "lc-wx-temp"); tp.setAttribute("aria-hidden", "true"); tp.append(el("b", hi + "°"), el("span", lo + "°"));
      var rn = el("div", "", "lc-wx-rain"); rn.setAttribute("aria-hidden", "true");
      rn.innerHTML = '<svg viewBox="0 0 12 16" width="9" height="12"><path d="M6 1C4 5 1.5 7.5 1.5 10.5a4.5 4.5 0 0 0 9 0C10.5 7.5 8 5 6 1z" fill="currentColor"/></svg>';
      rn.appendChild(document.createTextNode(pop != null ? pop + "%" : (rain >= 1 ? Math.round(rain) + " mm" : "0")));
      var bar = el("div", "", "lc-wx-bar"); bar.setAttribute("aria-hidden", "true"); var fill = el("i"); fill.style.width = Math.max(0, Math.min(100, pop != null ? pop : rain * 2)) + "%"; bar.appendChild(fill);
      var mm = el("div", rain >= 1 ? Math.round(rain) + " mm" : "dry", "lc-wx-mm"); mm.setAttribute("aria-hidden", "true");
      var wd = el("div", "", "lc-wx-wind" + (gust >= 60 ? " lc-wx-strong" : "")); wd.setAttribute("aria-hidden", "true");
      wd.innerHTML = '<svg viewBox="0 0 16 12" width="12" height="9"><path d="M1 4h9a2 2 0 1 0-2-2M1 8h12a2 2 0 1 1-2 2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>';
      wd.appendChild(document.createTextNode(Math.round(gust)));
      li.append(top, ic, tp, rn, bar, mm, wd); row.appendChild(li);
      if (rain >= 50) warn.push(day(t) + ": heavy rain (" + Math.round(rain) + " mm) may flood roads");
      if (gust >= 60) warn.push(day(t) + ": strong wind gusts up to " + Math.round(gust) + " km/h");
    });
    if (warn.length) { var box = el("p", "", "lc-weather-warn"); box.appendChild(el("strong", "Plan ahead: ")); box.appendChild(document.createTextNode(warn.join("; ") + ". Ask the " + noun + " about its plan if you cannot reach your session.")); slot.appendChild(box); }
    slot.appendChild(row);
    slot.appendChild(el("p", "High and low °C, chance of rain and expected rainfall, and top wind gusts in km/h.", "lc-small lc-wx-key"));
    var p = el("p", "", "lc-small"), a = el("a", "PAGASA severe weather bulletins"); a.href = PAGASA; a.target = "_blank"; a.rel = "noopener";
    p.append(document.createTextNode("Forecast: Open-Meteo (CC BY 4.0), for the " + noun + "'s area. For typhoon signals and official warnings, check "), a, document.createTextNode("."));
    slot.appendChild(p);
  }
  function nearRec(slot) { return {id: slot.dataset.wid, x: slot.dataset.x === "" ? null : +slot.dataset.x, y: slot.dataset.y === "" ? null : +slot.dataset.y}; }
  function renderWeather() {
    if (card) document.querySelectorAll(".lc-weather-card:not(.lc-weather-near)").forEach(function (slot) { fillWeather(slot); });
    document.querySelectorAll(".lc-weather-near[data-on]").forEach(function (slot) { fillWeather(slot, nearRec(slot), "hospital"); });
  }
  document.addEventListener("toggle", function (e) {
    var d = e.target; if (!d.open || !d.matches || !d.matches("details.lc-near-item")) return;
    var slot = d.querySelector(".lc-weather-near"); if (!slot || slot.dataset.on) return;
    slot.dataset.on = "1"; fillWeather(slot, nearRec(slot), "hospital");
  }, true);
  window.addEventListener("rcm:locator-card", function (e) { card = e.detail; renderCard(); renderWeather(); });
}());
