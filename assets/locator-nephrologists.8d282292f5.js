/* Nephrologists by region (Dec 14 2026, Dr. Rivero): a region choropleth of the Philippine Society of Nephrology's 2026
   count of adult and pediatric nephrologists, as people per million (PSA 2024 census). Counts and populations ship in
   CFG.nephrologists (from data/locator/psn-nephrologists-2026.json, via tools/locator/build_locator.py); the region shapes
   are the Provinces & regions file (CFG.boundaries.data), so nothing new is downloaded until the layer is turned on.
   PSN's table has no Negros Island Region row: Negros Occidental is drawn with Western Visayas and Negros Oriental and
   Siquijor with Central Visayas, as PSN counts them. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent), D = CFG.nephrologists, B = CFG.boundaries;
  if (!D || !B || !B.data) return;
  var IDS = ["nf-fill", "nf-none", "nf-line", "nf-label"];
  var on = false, view = "all", shapes = null, labels = null, loading = null, map = null, popup = null, status = null, legendBox = null, mapKey = null;
  var byCode = {}, byKey = {};
  var byLine = {};
  D.regions.forEach(function (r) {
    byKey[r.key] = r;
    r.psgc.forEach(function (c) { byCode[c] = r; });
    (r.outline || []).forEach(function (c) { byLine[c] = r; });
  });
  var VIEWS = {
    all: {label: "All", noun: "nephrologists", breaks: [5, 8, 11, 20]},
    adult: {label: "Adult", noun: "adult nephrologists", breaks: [5, 7, 9, 15]},
    peds: {label: "Pediatric", noun: "pediatric nephrologists", breaks: [0.5, 0.8, 1.2, 2]}
  };
  function count(r, v) { return v === "adult" ? r.adult : v === "peds" ? r.peds : r.adult + r.peds; }
  function rate(r, v) { return count(r, v) / r.pop * 1e6; }
  function fmtRate(x, v) { return x === 0 ? "0" : x.toFixed(v === "peds" && x < 10 ? 2 : 1); }
  function num(n) { return Number(n).toLocaleString("en-US"); }
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  function dark() { return /\bdark\b/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function shade() { return document.documentElement.getAttribute("data-shade"); }
  function pal() {
    if (shade() === "epaper") return {steps: ["#ececec", "#c4c4c4", "#9a9a9a", "#6a6a6a", "#333333"], none: "#ffffff", hatch: "#111111", line: "#111111", text: "#111111", halo: "#ffffff"};
    if (dark()) return {steps: ["#1d3b3f", "#24585d", "#2f7a7f", "#47a3a6", "#7fd0d1"], none: "#3a2a2e", hatch: "#e7a0a0", line: "#cbd5e1", text: "#f1f5f9", halo: "#0f1520"};
    return {steps: ["#e3f2f1", "#b5dcd9", "#7cbfbb", "#3f9a97", "#12676b"], none: "#fbeceb", hatch: "#b42318", line: "#475569", text: "#0f2f33", halo: "#ffffff"};
  }
  function bin(x, v) { var b = VIEWS[v].breaks, i = 0; while (i < b.length && x >= b[i]) i++; return i; }
  function say(t) { if (status) status.textContent = t; }
  function announce(t) { var live = document.getElementById("lc-live"); if (live) live.textContent = t; }
  function before(kind) { if (api && api.overlayBefore) return api.overlayBefore(kind || "marker"); return ["lm-clusters", "fa-clusters", "cluster-shadow", "clusters"].filter(function (id) { return map.getLayer(id); })[0]; }
  function remove() { if (!map) return; IDS.forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); }); }
  function credit() {
    api.setOverlayCredit("nephrologists", on ? 'Nephrologists: Philippine Society of Nephrology (PSN, 2026) · Population: <a href="https://psa.gov.ph/statistics/population-and-housing" target="_blank" rel="noopener">PSA 2024 POPCEN</a>' : null);
  }
  function hatchImage() {
    var p = pal(), data = new Uint8Array(8 * 8 * 4), hex = p.hatch.slice(1), bg = p.none.slice(1);
    function rgb(h) { return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
    var fg = rgb(hex), back = rgb(bg);
    for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) {
      var i = (y * 8 + x) * 4, line = (x + y) % 8 < 2, c = line ? fg : back;
      data[i] = c[0]; data[i + 1] = c[1]; data[i + 2] = c[2]; data[i + 3] = 255;
    }
    return {width: 8, height: 8, data: data};
  }
  // One feature per drawn area, tagged with its PSN region key; NIR itself is left out (its provinces stand in).
  function build(d) {
    var feats = [];
    d.shapes.features.forEach(function (f) {
      var c = f.properties.c, r = byCode[c];
      // Outline-only shapes: a region drawn from its provinces keeps its own border (Region IX without Sulu).
      if (!r && byLine[c]) { feats.push({type: "Feature", geometry: f.geometry, properties: {key: byLine[c].key, lineOnly: true}}); return; }
      if (!r) return;
      feats.push({type: "Feature", geometry: f.geometry, properties: {key: r.key, area: f.properties.n,
        part: f.properties.k === "province", moved: (r.moved || []).indexOf(c) >= 0}});
    });
    shapes = {type: "FeatureCollection", features: feats};
    var pts = [];
    d.labels.features.forEach(function (f) {
      if (f.properties.k !== "region") return;
      var r = null;
      D.regions.forEach(function (x) { if (x.name === f.properties.n) r = x; });
      if (r) pts.push({type: "Feature", geometry: f.geometry, properties: {key: r.key}});
    });
    labels = {type: "FeatureCollection", features: pts};
  }
  function fillExpr(p) {
    var e = ["match", ["get", "key"]];
    D.regions.forEach(function (r) { var x = rate(r, view); e.push(r.key, x === 0 ? p.none : p.steps[bin(x, view)]); });
    e.push(p.steps[0]);
    return e;
  }
  function labelExpr() {
    var e = ["match", ["get", "key"]];
    D.regions.forEach(function (r) { var x = rate(r, view); e.push(r.key, x === 0 ? "None" : fmtRate(x, view)); });
    e.push("");
    return e;
  }
  function zeroKeys() { return D.regions.filter(function (r) { return count(r, view) === 0; }).map(function (r) { return r.key; }); }
  function layers() {
    if (!on || !shapes || !map || !map.getLayer("clusters")) return;
    remove();
    if (!map.getSource("nf-shapes")) map.addSource("nf-shapes", {type: "geojson", data: shapes});
    if (!map.getSource("nf-labels")) map.addSource("nf-labels", {type: "geojson", data: labels});
    if (map.hasImage("nf-hatch")) map.removeImage("nf-hatch");
    map.addImage("nf-hatch", hatchImage());
    var p = pal(), b = before(), font = map.getStyle().layers.filter(function (l) { return l.layout && l.layout["text-font"]; })[0];
    font = font ? font.layout["text-font"] : ["Noto Sans Regular"];
    map.addLayer({id: "nf-fill", type: "fill", source: "nf-shapes", filter: ["!=", ["get", "lineOnly"], true], paint: {"fill-color": fillExpr(p), "fill-opacity": 0.72}}, before("fill"));
    map.addLayer({id: "nf-none", type: "fill", source: "nf-shapes", filter: ["all", ["!=", ["get", "lineOnly"], true], ["in", ["get", "key"], ["literal", zeroKeys()]]],
      paint: {"fill-pattern": "nf-hatch", "fill-opacity": 0.75}}, before("fill"));
    map.addLayer({id: "nf-line", type: "line", source: "nf-shapes", filter: ["!", ["get", "part"]],
      paint: {"line-color": p.line, "line-width": ["interpolate", ["linear"], ["zoom"], 4, 0.8, 9, 1.8], "line-opacity": 0.8}}, before("line"));
    map.addLayer({id: "nf-label", type: "symbol", source: "nf-labels", maxzoom: 8,
      layout: {"text-field": labelExpr(), "text-font": font, "text-size": 13, "text-allow-overlap": false},
      paint: {"text-color": p.text, "text-halo-color": p.halo, "text-halo-width": 1.8}}, b);
  }
  // The same key on the map itself (the Layers drawer is closed while people look at the map).
  function mapLegend(ranges, p) {
    var anchor = document.getElementById("lc-pop-map-legend");
    if (!anchor) return;
    if (!mapKey) {
      mapKey = el("details", "", "lc-pop-map-legend lc-nf-map-legend"); mapKey.id = "lc-nf-map-legend";
      mapKey.setAttribute("aria-label", "Nephrologists legend");
      if (!window.matchMedia || !window.matchMedia("(max-width: 640px)").matches) mapKey.open = true;
      anchor.parentNode.insertBefore(mapKey, anchor.nextSibling);
    }
    var keep = mapKey.open, v = view;
    mapKey.innerHTML = '<summary>Nephrologists key</summary><b>' + esc(VIEWS[v].label) + ' nephrologists per million people · PSN 2026</b><div class="lc-pop-legend">'
      + ranges.map(function (t, i) { return '<span><i style="background:' + p.steps[i] + '"></i>' + esc(t) + '</span>'; }).join("")
      + '<span><i style="background:repeating-linear-gradient(45deg,' + p.hatch + ' 0 2px,' + p.none + ' 2px 6px)"></i>None listed</span></div>';
    mapKey.open = keep;
    var pop = document.getElementById("lc-pop-map-legend");
    mapKey.classList.toggle("lc-nf-raised", !!pop && !pop.hidden);
    mapKey.hidden = !on;
  }
  function legend() {
    if (!legendBox) return;
    var p = pal(), b = VIEWS[view].breaks, v = view, html = "";
    var ranges = ["Under " + fmtRate(b[0], v)].concat(b.slice(0, -1).map(function (x, i) { return fmtRate(x, v) + " to " + fmtRate(b[i + 1], v); }), [fmtRate(b[b.length - 1], v) + " or more"]);
    html += '<b>' + esc(VIEWS[v].label) + ' nephrologists per million people</b><div class="lc-pop-legend">';
    ranges.forEach(function (t, i) { html += '<span><i style="background:' + p.steps[i] + '"></i>' + esc(t) + '</span>'; });
    html += '<span><i class="lc-nf-none-key" style="background:repeating-linear-gradient(45deg,' + p.hatch + ' 0 2px,' + p.none + ' 2px 6px)"></i>None listed</span></div>';
    var zero = D.regions.filter(function (r) { return count(r, v) === 0; }).map(function (r) { return r.name; });
    if (zero.length) html += '<p class="lc-nf-zero"><b>No ' + esc(VIEWS[v].noun) + ' listed:</b> ' + esc(zero.join(" and ")) + '. The nearest listed one is in another region.</p>';
    legendBox.innerHTML = html;
    mapLegend(ranges, p);
  }
  function paint() { legend(); if (on) layers(); }
  function popupFor(f, lngLat) {
    var r = byKey[f.properties.key];
    if (!r) return;
    var lines = [], title = f.properties.moved ? f.properties.area + " (counted with " + r.name + ")" : r.name;
    var total = r.adult + r.peds;
    lines.push("Adult: " + num(r.adult) + " (" + fmtRate(rate(r, "adult"), "adult") + " per million)");
    lines.push("Pediatric: " + num(r.peds) + " (" + fmtRate(rate(r, "peds"), "peds") + " per million)");
    lines.push("All: " + num(total) + " (" + fmtRate(rate(r, "all"), "all") + " per million)");
    lines.push("2024 population: " + num(r.pop));
    var warn = total === 0 ? "No nephrologist is listed in this region." : (r.peds === 0 ? "No pediatric nephrologist is listed in this region." : "");
    if (popup) popup.remove();
    window.dispatchEvent(new CustomEvent("rcm:popup-open", {detail: "neph"}));
    popup = new window.maplibregl.Popup({maxWidth: "290px", focusAfterOpen: false}).setLngLat(lngLat)
      .setHTML('<div class="lc-pop-popup lc-nf-popup"><b>' + esc(title) + '</b><p>' + lines.map(esc).join("<br>") + '</p>'
        + (warn ? '<p class="lc-nf-warn">' + esc(warn) + '</p>' : '') + '<p class="lc-small">PSN, 2026: nephrologists listed by region, not a count of full-time practice.</p></div>')
      .addTo(map);
    announce(title + ". " + lines.join(". ") + (warn ? ". " + warn : ""));
  }
  function onClick(e) {
    if (!on || !map.getLayer("nf-fill")) return;
    var markers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot", "fa-clusters", "fa-points", "lm-points", "lm-clusters", "place-pin", "hz-fill", "hz-fill-2"].filter(function (id) { return !!map.getLayer(id); });
    if (markers.length && map.queryRenderedFeatures(e.point, {layers: markers}).length) return;
    var hit = map.queryRenderedFeatures(e.point, {layers: ["nf-fill"]});
    if (hit.length) popupFor(hit[0], e.lngLat);
  }
  function load() {
    if (shapes) return Promise.resolve();
    if (!loading) loading = fetch(B.data).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(build).catch(function (e) { loading = null; throw e; });
    return loading;
  }
  var clickBound = false;
  function css() {
    if (document.getElementById("lc-nf-css")) return;
    var st = el("style"); st.id = "lc-nf-css";
    st.textContent = ".lc-nf-legend{margin-top:8px;font-size:11.5px;line-height:1.35}.lc-nf-legend .lc-pop-legend{margin-top:4px}"
      + ".lc-nf-zero{margin:6px 0 0;padding:4px 0 4px 8px;border-left:3px solid #b42318;font-size:12px}"
      + ".lc-nf-warn{margin:6px 0 0!important;padding-left:8px;border-left:3px solid #b42318;font-weight:700}"
      + ".lc-nf-popup .lc-small{margin-top:6px!important;opacity:.85}"
      + "html[data-theme~=dark] .lc-nf-zero,html[data-theme~=dark] .lc-nf-warn{border-left-color:#f08c8c}"
      + "html[data-shade=epaper] .lc-nf-zero,html[data-shade=epaper] .lc-nf-warn{border-left-color:#111}"
      + "@media(min-width:641px){.lc-nf-map-legend{bottom:62px}.lc-nf-map-legend.lc-nf-raised{bottom:150px}}.lc-nf-map-legend>summary{font-weight:700}"
      + ".lc-nf-map-legend:not([open])>summary~*{display:none}";
    document.head.appendChild(st);
  }
  function initToggle() {
    var layersBox = document.getElementById("lc-layers");
    if (!layersBox || document.getElementById("lc-nf-toggle")) return;
    css();
    var slot = document.getElementById("lc-workforce-layers");
    if (!slot) { slot = el("div"); slot.id = "lc-workforce-layers"; layersBox.appendChild(slot); }
    var wrap = el("div", "", "lc-layer lc-nf");
    var toggle = el("button", "Nephrologists by region", "lc-chip"); toggle.id = "lc-nf-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false"); toggle.setAttribute("aria-controls", "lc-nf-options");
    var opts = el("div"); opts.id = "lc-nf-options"; opts.hidden = true;
    var sw = el("div", "", "lc-pop-switch"); sw.setAttribute("role", "group"); sw.setAttribute("aria-label", "Nephrologists shown");
    Object.keys(VIEWS).forEach(function (v) {
      var b = el("button", VIEWS[v].label, "lc-chip"); b.type = "button"; b.setAttribute("data-nf", v); b.setAttribute("aria-pressed", String(v === view));
      b.addEventListener("click", function () {
        view = v;
        sw.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x.getAttribute("data-nf") === view)); });
        if (popup) popup.remove();
        paint();
        announce(VIEWS[view].label + " nephrologists per million people");
      });
      sw.appendChild(b);
    });
    legendBox = el("div", "", "lc-nf-legend"); legendBox.setAttribute("aria-label", "Nephrologists legend");
    var u = D.unspecified, a = D.abroad;
    var note = el("p", "", "lc-pop-note");
    note.innerHTML = "Source: Philippine Society of Nephrology (PSN), 2026. Counts are nephrologists PSN lists in each region, not a count of full-time practice. "
      + "Not on the map: " + num(u.adult + u.peds) + " with no region on record (" + u.adult + " adult, " + u.peds + " pediatric) and "
      + num(a.adult + a.peds) + " abroad (" + a.adult + " adult, " + a.peds + " pediatric). Rates use the PSA 2024 census. "
      + "Negros is counted with Western and Central Visayas, as in PSN's table; Sulu with Bangsamoro, as in the PSA census. "
      + '<a href="#lc-nephrologists">See the table</a>.';
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    opts.append(sw, legendBox, note);
    wrap.append(toggle, status, opts);
    slot.appendChild(wrap);
    legend();
    var popToggle = document.getElementById("lc-pop-toggle");
    if (popToggle) popToggle.addEventListener("click", function () { setTimeout(legend, 0); });
    toggle.addEventListener("click", function () {
      on = !on; toggle.setAttribute("aria-checked", String(on)); opts.hidden = !on; credit();
      if (!on) { remove(); if (popup) popup.remove(); if (mapKey) mapKey.hidden = true; say(""); announce("Nephrologists layer off"); return; }
      say("Loading regions...");
      load().then(function () { say(""); paint(); announce("Nephrologists layer on. Tap a region for its counts."); })
        .catch(function () { say("Regions could not load. Turn the layer off and on to retry."); });
    });
  }
  window.addEventListener("rcm:popup-open", function (e) { if (e.detail !== "neph" && popup) popup.remove(); });
  new MutationObserver(function () { paint(); }).observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade", "data-theme"]});
  api.onLayers(function (m) {
    map = m; initToggle();
    if (!clickBound) { clickBound = true; map.on("click", onClick); }
    layers();
  });
})();
