/* Flood & hazard zones layer: Project NOAH hazard maps (UP NOAH Center; flood and storm surge by PAGASA, landslide by
   UP NIGS), ODbL, served as one PMTiles file from this site's own tile server (tiles.renalcarematters.com). No tile,
   archive header or metadata is requested until the reader turns the layer on, and tiles only at zoom 13 or closer.
   Layers in the file: flood_5yr, flood_25yr, flood_100yr (attribute Var), landslide, debris_flow,
   storm_surge_ssa1..4 (attribute HAZ); values 1 low, 2 medium, 3 high. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent), conf = CFG.hazards;
  if (!conf || !conf.url) return;
  if (conf.preview) {
    var host = location.hostname, qs = new URLSearchParams(location.search);
    if (!(/\.pages\.dev$/.test(host) || host === "localhost" || host === "127.0.0.1" || qs.get("hz") === "1")) return;
  }
  var MINZOOM = 13;  // NOAH tiles are about 2-3 MB each at zoom 9-11 and 0.6 MB at 12; 0.17 MB at 13 keeps a phone screen near 1-2 MB
  var HAZ = {
    flood: {label: "Flood", years: {"5": "5-year rain", "25": "25-year rain", "100": "100-year rain"},
      levels: ["up to 0.5 m deep", "0.5 to 1.5 m deep", "deeper than 1.5 m"]},
    surge: {label: "Storm surge", adv: {"1": "Advisory 1 (surge 2 to 3 m)", "2": "Advisory 2 (surge 3 to 4 m)", "3": "Advisory 3 (surge 4 to 5 m)", "4": "Advisory 4 (surge above 5 m)"},
      levels: ["low", "medium", "high"]},
    slide: {label: "Landslide", levels: ["low", "medium", "high"]}
  };
  var state = {on: false, kind: "flood", year: "100", adv: "4"};
  var map = null, toggle = null, status = null, legend = null, popup = null;
  var IDS = ["hz-fill", "hz-line", "hz-fill-2", "hz-line-2"];
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function epaper() { return document.documentElement.getAttribute("data-shade") === "epaper"; }
  function dark() { return /\bdark\b/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function colors() { return epaper() ? ["#d9d9d9", "#8c8c8c", "#262626"] : ["#f2c94c", "#eb7a22", "#c0262d"]; }
  function sourceLayers() {
    if (state.kind === "flood") return [["flood_" + state.year + "yr", "Var"]];
    if (state.kind === "surge") return [["storm_surge_ssa" + state.adv, "HAZ"]];
    return [["landslide", "HAZ"], ["debris_flow", "HAZ"]];
  }
  function valueExpr(attr) { return ["to-number", ["get", attr], 0]; }
  function colorExpr(attr) { var c = colors(); return ["match", valueExpr(attr), 1, c[0], 2, c[1], 3, c[2], "rgba(0,0,0,0)"]; }
  function say(t) { if (status) status.textContent = t; }
  function credit() {
    api.setOverlayCredit("hazards", state.on ? 'Hazard maps: <a href="https://noah.up.edu.ph/" target="_blank" rel="noopener">Project NOAH</a> (UP NOAH Center; PAGASA, UP NIGS), ODbL' : null);
  }
  function before(kind) { if (api && api.overlayBefore) return api.overlayBefore(kind || "marker"); return ["lm-clusters", "fa-clusters", "clusters"].filter(function (id) { return map.getLayer(id); })[0]; }
  function remove() {
    if (popup) { popup.remove(); popup = null; }
    if (!map) return;
    IDS.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
  }
  function layers() {
    if (!state.on || !map || !map.getLayer("clusters")) return;
    remove();
    if (!map.getSource("hazards")) map.addSource("hazards", {type: "vector", url: "pmtiles://" + conf.url, maxzoom: 14});
    var b = before(), op = dark() ? 0.5 : 0.42;
    sourceLayers().forEach(function (pair, i) {
      var suffix = i ? "-2" : "";
      map.addLayer({id: "hz-fill" + suffix, type: "fill", source: "hazards", "source-layer": pair[0], minzoom: MINZOOM,
        paint: {"fill-color": colorExpr(pair[1]), "fill-opacity": op}}, before("fill"));
      map.addLayer({id: "hz-line" + suffix, type: "line", source: "hazards", "source-layer": pair[0], minzoom: 14,
        paint: {"line-color": colorExpr(pair[1]), "line-width": 0.6, "line-opacity": 0.8}}, before("line"));
    });
    zoomNote();
  }
  function zoomNote() {
    if (!state.on || !map) return;
    say(map.getZoom() < MINZOOM ? "Zoom in to neighborhood level to see hazard areas." : "Showing " + summary() + ". Tap a colored area for details.");
  }
  function summary() {
    if (state.kind === "flood") return "flood hazard in a " + HAZ.flood.years[state.year];
    if (state.kind === "surge") return "storm surge hazard, " + HAZ.surge.adv[state.adv];
    return "landslide and debris flow hazard";
  }
  function renderLegend() {
    if (!legend) return;
    legend.textContent = "";
    var c = colors(), lv = HAZ[state.kind].levels, names = ["Low", "Medium", "High"];
    for (var i = 0; i < 3; i++) {
      var row = el("span", "", "lc-hz-key"), sw = el("i");
      sw.style.background = c[i]; sw.setAttribute("aria-hidden", "true");
      row.append(sw, document.createTextNode(names[i] + (state.kind === "flood" ? " · " + lv[i] : "")));
      legend.appendChild(row);
    }
  }
  function describe(f) {
    var layer = f.sourceLayer || "", v = +(f.properties.Var || f.properties.HAZ || 0);
    var name = ["", "Low", "Medium", "High"][v] || "Unrated";
    if (/^flood_/.test(layer)) {
      var yr = layer.replace("flood_", "").replace("yr", "");
      return ["Flood hazard: " + name, "Water " + (HAZ.flood.levels[v - 1] || "") + " in a " + (HAZ.flood.years[yr] || "heavy rain") + "."];
    }
    if (/^storm_surge_ssa/.test(layer)) return ["Storm surge hazard: " + name, (HAZ.surge.adv[layer.slice(-1)] || "Storm surge") + "."];
    if (layer === "debris_flow") return ["Debris flow or alluvial fan hazard: " + name, "Areas where rain-driven debris and mud can flow downhill."];
    return ["Landslide hazard: " + name, "Slopes that may slide in heavy rain or earthquakes."];
  }
  function onClick(e) {
    if (!state.on || !map.getLayer("hz-fill")) return;
    var markers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot", "fa-clusters", "fa-points", "lm-points", "lm-clusters", "place-pin"].filter(function (id) { return map.getLayer(id); });
    if (markers.length && map.queryRenderedFeatures(e.point, {layers: markers}).length) return;
    var fills = ["hz-fill", "hz-fill-2"].filter(function (id) { return map.getLayer(id); });
    var hits = map.queryRenderedFeatures(e.point, {layers: fills});
    if (!hits.length) return;
    hits.sort(function (a, b) { return +(b.properties.Var || b.properties.HAZ || 0) - +(a.properties.Var || a.properties.HAZ || 0); });
    var lines = describe(hits[0]), box = el("div", "", "lc-hz-pop");
    box.append(el("b", lines[0]), el("p", lines[1]), el("p", "Modeled hazard from Project NOAH, not current conditions. Follow PAGASA and your local government for warnings.", "lc-small"));
    if (popup) popup.remove();
    window.dispatchEvent(new CustomEvent("rcm:popup-open", {detail: "hazards"}));
    popup = new window.maplibregl.Popup({maxWidth: "280px", focusAfterOpen: false}).setLngLat(e.lngLat).setDOMContent(box).addTo(map);
  }
  function radio(name, value, text, checked, onChange) {
    var row = el("label"), input = el("input");
    input.type = "radio"; input.name = name; input.value = value; input.checked = checked;
    input.addEventListener("change", function () { if (input.checked) onChange(value); });
    row.append(input, document.createTextNode(text));
    return row;
  }
  function initToggle() {
    var slot = document.getElementById("lc-hazard-layers");
    if (!slot || document.getElementById("lc-hz-toggle")) return;
    toggle = el("button", "Flood & hazard zones", "lc-chip"); toggle.id = "lc-hz-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false"); toggle.setAttribute("aria-controls", "lc-hz-options");
    var options = el("div"); options.id = "lc-hz-options"; options.hidden = true;
    var kinds = el("fieldset", "", "lc-hz-set"); kinds.appendChild(el("legend", "Hazard"));
    var years = el("fieldset", "", "lc-hz-set"); years.appendChild(el("legend", "Rain scenario"));
    var advs = el("fieldset", "", "lc-hz-set"); advs.appendChild(el("legend", "Storm surge advisory"));
    function sync() { years.hidden = state.kind !== "flood"; advs.hidden = state.kind !== "surge"; renderLegend(); layers(); }
    [["flood", "Flood"], ["surge", "Storm surge"], ["slide", "Landslide & debris flow"]].forEach(function (k) {
      kinds.appendChild(radio("lc-hz-kind", k[0], k[1], state.kind === k[0], function (v) { state.kind = v; sync(); }));
    });
    Object.keys(HAZ.flood.years).forEach(function (y) {
      years.appendChild(radio("lc-hz-year", y, HAZ.flood.years[y] + (y === "100" ? " (widest)" : ""), state.year === y, function (v) { state.year = v; sync(); }));
    });
    Object.keys(HAZ.surge.adv).forEach(function (a) {
      advs.appendChild(radio("lc-hz-adv", a, HAZ.surge.adv[a] + (a === "4" ? ", widest" : ""), state.adv === a, function (v) { state.adv = v; sync(); }));
    });
    legend = el("div", "", "lc-hz-legend"); legend.setAttribute("aria-label", "Hazard legend");
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    options.append(kinds, years, advs, legend,
      el("p", "Project NOAH hazard maps show areas that could flood, be hit by storm surge or slide in a severe event. They are models, not a forecast or live flooding. A center in a hazard area may still have a plan for bad weather: ask it. For warnings, follow PAGASA and your local government.", "lc-pop-note"),
      status);
    var wrapper = el("div", "", "lc-layer"); wrapper.append(toggle, options); slot.appendChild(wrapper);
    sync();
    toggle.addEventListener("click", function () {
      state.on = !state.on; toggle.setAttribute("aria-checked", String(state.on)); options.hidden = !state.on;
      if (state.on) { layers(); } else { remove(); if (map && map.getSource("hazards")) map.removeSource("hazards"); say(""); }
      credit();
    });
  }
  new MutationObserver(function () { renderLegend(); if (state.on) layers(); })
    .observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade", "data-theme"]});
  window.addEventListener("rcm:popup-open", function (e) { if (e.detail !== "hazards" && popup) { popup.remove(); popup = null; } });
  api.onLayers(function (m) {
    map = m; initToggle(); layers();
    if (map._rcmHazardsWired) return;
    map._rcmHazardsWired = true;
    map.on("zoomend", zoomNote);
    map.on("click", onClick);
    map.on("error", function (e) { if (state.on && e && e.sourceId === "hazards") say("Hazard maps could not load. Turn the layer off and on to retry."); });
  });
})();
