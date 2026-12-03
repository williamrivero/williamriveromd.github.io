/* Financial assistance layer. No data requests until opt-in. */
(function () {
  "use strict";
  var api = window.RCMLocator;
  if (!api || !api.financialAssistance) return;
  var root = "/kidney-care/data/financial-assistance/";
  var enabled = false, manifest = null, map = null, popup = null, generation = 0;
  var cache = Object.create(null), pending = [], boundMap = null;
  var ids = ["fa-clusters", "fa-count", "fa-points"], source = "financial-assistance";
  var button, options, status, card = document.getElementById("lc-card");
  var labels = { dswd: "DSWD office", pcso: "PCSO branch", malasakit: "Malasakit Center" };
  var colors = { dswd: "#0072b2", pcso: "#d55e00", malasakit: "#cc79a7" };
  function escape(value) {
    return String(value || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function link(url, text) {
    return '<a target="_blank" rel="noopener" href="' + escape(url) + '">' + escape(text) + '</a>';
  }
  function message(text) { status.textContent = text; }
  function cancel() {
    generation++;
    pending.forEach(function (controller) { controller.abort(); });
    pending = [];
  }
  async function get(file) {
    if (cache[file]) return cache[file];
    var controller = new AbortController(); pending.push(controller);
    try {
      var response = await fetch(root + file, { signal: controller.signal, cache: "default" });
      if (!response.ok) throw new Error("Assistance data unavailable");
      var value = await response.json(); cache[file] = value; return value;
    } finally { pending = pending.filter(function (c) { return c !== controller; }); }
  }
  function badgeHtml(p) {
    return '<div class="lc-fa-badge"><span class="lc-badge">⬢ Malasakit Center</span>' +
      '<p class="lc-small">Call ahead: office hours and requirements change.</p>' +
      '<p class="lc-src">' + link(p.source, "DSWD NCR Citizen’s Charter 2025, 2nd edition") +
      ' · Snapshot ' + escape(window.lcFormatDate(p.snapshot)) + ' · Coverage: NCR only.</p></div>';
  }
  function updateBadge() {
    if (!card) return;
    var old = card.querySelector(".lc-fa-badge");
    var p = enabled && manifest && manifest.badges[card.dataset.centerId];
    if (!p || !card.querySelector(".lc-cn")) { if (old) old.remove(); return; }
    var slot = card.querySelector(".lc-fa-slot");
    if (!old && slot) slot.innerHTML = badgeHtml(p);
  }
  function image(kind) {
    var size = 32, bytes = new Uint8Array(size * size * 4);
    var rgb = colors[kind].slice(1).match(/../g).map(function (s) { return parseInt(s, 16); });
    for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
      var dx = Math.abs(x - 15.5), dy = Math.abs(y - 15.5);
      var d = kind === "dswd" ? Math.max(Math.max(dx, dy), Math.min(dx, dy) * 3) :
        kind === "pcso" ? Math.max(y - 15.5, dx * 1.7 - (y - 15.5) * 0.8) : Math.max(dy, dx * 0.866 + dy * 0.5);
      if (d > 13) continue;
      var i = (y * size + x) * 4, border = d > 10;
      bytes[i] = border ? 255 : rgb[0]; bytes[i + 1] = border ? 255 : rgb[1]; bytes[i + 2] = border ? 255 : rgb[2]; bytes[i + 3] = 255;
    }
    return { width: size, height: size, data: bytes };
  }
  function install(currentMap) {
    map = currentMap;
    if (boundMap !== map) {
      boundMap = map;
      map.on("moveend", function () { if (enabled && manifest) refresh(); });
      map.on("click", "fa-clusters", async function (event) {
        if (!enabled) return;
        var feature = event.features[0], clusterSource = map.getSource(source);
        try {
          var zoom = await clusterSource.getClusterExpansionZoom(feature.properties.cluster_id);
          if (enabled && map.getSource(source) === clusterSource) map.easeTo({ center: feature.geometry.coordinates, zoom: zoom, duration: 0 });
        } catch (_) { /* Source may have been removed while the cluster expanded. */ }
      });
      map.on("click", "fa-points", function (event) {
        if (!enabled) return;
        var feature = event.features[0], p = feature.properties;
        if (popup) popup.remove();
        popup = new window.maplibregl.Popup({ maxWidth: "290px" }).setLngLat(feature.geometry.coordinates)
          .setHTML('<div class="lc-pop-popup"><b>' + escape(p.name) + '</b><p>' + escape(labels[p.type]) +
            '<br>' + escape(p.address) + '</p><p>' + escape(p.precision) + '</p>' +
            (p.phone ? '<p>' + escape(p.phone) + '</p>' : '') +
            '<p>Call ahead: office hours and requirements change.</p><p>' +
            link(p.url, p.type === "pcso" ? "PCSO Medical Assistance Program" : "Official source") +
            '</p><p class="lc-src">Snapshot ' + escape(window.lcFormatDate(p.snapshot)) + '</p></div>').addTo(map);
      });
      ["fa-clusters", "fa-points"].forEach(function (id) {
        map.on("mouseenter", id, function () { map.getCanvas().style.cursor = "pointer"; });
        map.on("mouseleave", id, function () { map.getCanvas().style.cursor = ""; });
      });
    }
    if (!enabled || !manifest || !map.getLayer("clusters")) return;
    if (!map.getSource(source)) map.addSource(source, { type: "geojson", cluster: true, clusterRadius: 44,
      clusterMaxZoom: 13, data: { type: "FeatureCollection", features: [] } });
    Object.keys(labels).forEach(function (kind) {
      if (!map.hasImage("fa-" + kind)) map.addImage("fa-" + kind, image(kind), { pixelRatio: 2 });
    });
    if (!map.getLayer(ids[0])) {
      map.addLayer({ id: ids[0], type: "circle", source: source, filter: ["has", "point_count"],
        paint: { "circle-radius": 17, "circle-color": "#35404f", "circle-stroke-width": 2, "circle-stroke-color": "#ffffff" } }, "clusters");
      map.addLayer({ id: ids[1], type: "symbol", source: source, filter: ["has", "point_count"],
        layout: { "text-field": ["get", "point_count_abbreviated"], "text-size": 12, "text-font": ["Noto Sans Regular"] },
        paint: { "text-color": "#ffffff" } }, "clusters");
      map.addLayer({ id: ids[2], type: "symbol", source: source, filter: ["!", ["has", "point_count"]],
        layout: { "icon-image": ["concat", "fa-", ["get", "type"]], "icon-allow-overlap": true } }, "clusters");
    }
    refresh();
  }
  async function refresh() {
    if (!enabled || !manifest || !map || !map.getSource(source)) return;
    cancel(); var token = generation;
    var bounds = map.getBounds();
    var visible = manifest.shards.filter(function (s) {
      var b = s.bounds;
      return b[0] <= bounds.getEast() + 0.2 && b[2] >= bounds.getWest() - 0.2 &&
        b[1] <= bounds.getNorth() + 0.2 && b[3] >= bounds.getSouth() - 0.2;
    });
    message("Loading financial assistance…"); options.setAttribute("aria-busy", "true");
    try {
      var collections = await Promise.all(visible.map(function (s) { return get(s.file); }));
      if (!enabled || token !== generation) return;
      var features = [].concat.apply([], collections.map(function (c) { return c.features; }));
      map.getSource(source).setData({ type: "FeatureCollection", features: features });
      message(features.length + " assistance locations in this area. " + Object.keys(manifest.badges).length + " hospital badges. " + manifest.coverage);
    } catch (error) {
      if (enabled && token === generation && error.name !== "AbortError") message("Could not load assistance locations. Turn the layer off and on to retry.");
    } finally { if (token === generation) options.setAttribute("aria-busy", "false"); }
  }
  async function toggle() {
    enabled = !enabled; button.setAttribute("aria-checked", String(enabled)); options.hidden = !enabled;
    cancel();
    if (!enabled) {
      if (popup) popup.remove();
      if (map) {
        ids.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
        if (map.getSource(source)) map.removeSource(source);
      }
      api.setOverlayCredit("financial-assistance", null); updateBadge(); return;
    }
    message("Loading financial assistance…"); options.setAttribute("aria-busy", "true");
    var token = generation;
    try {
      manifest = manifest || await get("manifest.json");
      if (!enabled || token !== generation) return;
      api.setOverlayCredit("financial-assistance", manifest.sources.map(function (s) { return link(s.url, s.name); }).join(" · ") +
        ' · Snapshot ' + escape(window.lcFormatDate(manifest.snapshot)) + ' · ' + escape(manifest.coverage) +
        ' · Geocoding: ' + link("https://www.openstreetmap.org/copyright", "© OpenStreetMap contributors (ODbL)"));
      updateBadge(); if (map) install(map);
    } catch (error) {
      if (enabled && token === generation && error.name !== "AbortError") {
        message("Could not load financial assistance. Turn the layer off and on to retry."); options.setAttribute("aria-busy", "false");
      }
    }
  }
  function init() {
    var slot = document.getElementById("lc-layers");
    if (!slot || document.getElementById("lc-fa-toggle")) return;
    slot.hidden = false;
    var wrapper = document.createElement("div");
    wrapper.className = "lc-layer lc-fa";
    wrapper.innerHTML = '<button type="button" class="lc-chip" id="lc-fa-toggle" role="switch" aria-checked="false" aria-controls="lc-fa-options">Financial assistance</button>' +
      '<div id="lc-fa-options" hidden><div class="lc-pop-legend" aria-label="Financial assistance legend">' +
      '<span><i class="lc-fa-key dswd"></i>DSWD office</span><span><i class="lc-fa-key pcso"></i>PCSO branch</span>' +
      '<span><i class="lc-fa-key malasakit"></i>Malasakit Center / hospital badge</span></div>' +
      '<p class="lc-pop-note">Call ahead: office hours and requirements change. An assistance location does not establish dialysis availability.</p>' +
      '<p class="lc-pop-note" id="lc-fa-status" role="status" aria-live="polite"></p></div>';
    slot.appendChild(wrapper);
    button = document.getElementById("lc-fa-toggle"); options = document.getElementById("lc-fa-options"); status = document.getElementById("lc-fa-status");
    button.addEventListener("click", toggle);
    if (card) new MutationObserver(updateBadge).observe(card, { childList: true });
    api.onLayers(install);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, { once: true }); else init();
}());
