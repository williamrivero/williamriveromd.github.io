/* Map views: Satellite imagery and 3D buildings, in the Layers panel.
   Satellite: EOxCloudless 2025 (Sentinel-2, about 10 m per pixel), CC BY-NC-SA 4.0, non-commercial use with the
   attribution below. Tiles come from EOX's server (tiles.maps.eox.at) only after the reader chooses Satellite; EOX
   then sees which map area is viewed, never the reader's location or searches.
   3D buildings: extruded from the building outlines and heights already in this site's own basemap (OpenStreetMap
   via Protomaps; OpenMapTiles when the fallback basemap is in use). No extra data. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent);
  var SAT_URL = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2025_3857/default/GoogleMapsCompatible/{z}/{y}/{x}.jpg";
  var SAT_CREDIT = 'Satellite: <a href="https://cloudless.eox.at" target="_blank" rel="noopener">EOxCloudless</a> by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025), CC BY-NC-SA 4.0';
  var state = {sat: false, b3d: false}, map = null, status = null;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)");
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function dark() { return /\bdark\b/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function epaper() { return document.documentElement.getAttribute("data-shade") === "epaper"; }
  function say(t) { if (status) status.textContent = t; }
  // Where the imagery goes: under the basemap's roads and labels, so streets and place names stay readable.
  function firstRoadOrLabel() {
    var layers = map.getStyle().layers || [];
    for (var i = 0; i < layers.length; i++) {
      var l = layers[i];
      if (l.source === "sat" || l.id === "kc-3d") continue;
      if (/^(nf-|pop-|hz-|drive-)/.test(l.id)) return l.id; // satellite goes under shaded map layers
      if (/^(roads?|transportation|tunnel|bridge|highway)/i.test(l.id) || l.type === "symbol") return l.id;
    }
    return undefined;
  }
  function buildingSource() {
    var style = map.getStyle(), src = style.sources || {};
    if (src.protomaps) return {source: "protomaps", layer: "buildings", height: ["coalesce", ["get", "height"], 6], base: ["coalesce", ["get", "min_height"], 0]};
    if (src.openmaptiles) return {source: "openmaptiles", layer: "building", height: ["coalesce", ["get", "render_height"], 6], base: ["coalesce", ["get", "render_min_height"], 0]};
    return null;
  }
  function apply() {
    if (!map || !map.getLayer("clusters")) return;
    // Satellite
    if (state.sat) {
      if (!map.getSource("sat")) map.addSource("sat", {type: "raster", tiles: [SAT_URL], tileSize: 256, maxzoom: 15, attribution: ""});
      if (!map.getLayer("sat")) map.addLayer({id: "sat", type: "raster", source: "sat", paint: {"raster-opacity": 1, "raster-saturation": epaper() ? -1 : 0, "raster-brightness-max": dark() ? 0.85 : 1}}, firstRoadOrLabel());
    } else {
      if (map.getLayer("sat")) map.removeLayer("sat");
      if (map.getSource("sat")) map.removeSource("sat");
    }
    // 3D buildings
    if (map.getLayer("kc-3d")) map.removeLayer("kc-3d");
    if (state.b3d) {
      var b = buildingSource();
      if (!b) { say("3D buildings are not available on this map style."); return; }
      var color = epaper() ? "#bdbdbd" : dark() ? "#3a4659" : state.sat ? "#e9e4da" : "#d8d3cb";
      var before = ["lm-clusters", "fa-clusters", "clusters"].filter(function (id) { return map.getLayer(id); })[0];
      map.addLayer({id: "kc-3d", type: "fill-extrusion", source: b.source, "source-layer": b.layer, minzoom: 15,
        filter: b.source === "protomaps" ? ["in", ["get", "kind"], ["literal", ["building", "building_part"]]] : ["!=", ["get", "hide_3d"], true],
        paint: {"fill-extrusion-color": color, "fill-extrusion-height": b.height, "fill-extrusion-base": b.base, "fill-extrusion-opacity": 0.85}}, before);
    }
    note();
  }
  function note() {
    var parts = [];
    if (state.b3d) parts.push(map.getZoom() < 15 ? "Zoom in to street level to see 3D buildings." : "Showing 3D buildings. Use the tilt button, or drag up with two fingers, to change the angle.");
    if (state.sat) parts.push(map.getZoom() > 15 ? "Satellite imagery is about 10 m per pixel, so it blurs this close." : "Satellite imagery from Sentinel-2, 2025.");
    say(parts.join(" "));
  }
  function credit() { api.setOverlayCredit("satellite", state.sat ? SAT_CREDIT : null); }
  function initPanel() {
    var slot = document.getElementById("lc-view-layers");
    if (!slot || document.getElementById("lc-view-sat")) return;
    var wrap = el("div", "", "lc-layer lc-view-box");
    var set = el("fieldset", "", "lc-hz-set lc-view-set"); set.appendChild(el("legend", "Map view"));
    [["map", "Map"], ["sat", "Satellite"]].forEach(function (v) {
      var row = el("label"), input = el("input");
      input.type = "radio"; input.name = "lc-view-base"; input.value = v[0]; input.checked = v[0] === "map";
      if (v[0] === "sat") input.id = "lc-view-sat";
      input.addEventListener("change", function () { if (!input.checked) return; state.sat = v[0] === "sat"; apply(); credit(); });
      row.append(input, document.createTextNode(v[1])); set.appendChild(row);
    });
    var row3 = el("label"), box = el("input"); box.type = "checkbox"; box.id = "lc-view-3d";
    row3.append(box, document.createTextNode("3D buildings")); set.appendChild(row3);
    box.addEventListener("change", function () {
      state.b3d = box.checked; apply();
      if (state.b3d && map.getPitch() < 5) map.easeTo({pitch: 55, zoom: Math.max(map.getZoom(), 15.5), duration: reduce.matches || epaper() ? 0 : 600});
      if (!state.b3d && map.getPitch() > 5) map.easeTo({pitch: 0, duration: reduce.matches || epaper() ? 0 : 400});
    });
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    wrap.append(set, el("p", "Satellite imagery loads from EOX (EOxCloudless, Sentinel-2) only when you choose it; EOX sees the map area, not your location or searches. 3D buildings use heights mapped in OpenStreetMap, so some are estimates.", "lc-pop-note"), status);
    slot.appendChild(wrap);
  }
  new MutationObserver(function () { if (state.sat || state.b3d) apply(); })
    .observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade", "data-theme"]});
  api.onLayers(function (m) {
    map = m; initPanel(); apply();
    if (map._rcmViewsWired) return;
    map._rcmViewsWired = true;
    map.on("zoomend", function () { if (state.sat || state.b3d) note(); });
  });
})();
