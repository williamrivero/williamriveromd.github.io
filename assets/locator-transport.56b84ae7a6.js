/* Transport layer. Explicit OSM stops only; all proximity is computed by build_transport.py. */
(function () {
  "use strict";
  var api = window.RCMLocator;
  if (!api) return;
  var base = "/kidney-care/data/transport/", on = false, manifest = null, nearby = null;
  var map = null, controller = null, generation = 0, card = null, popup = null;
  var modes = {bus: ["B", "Bus stop", "#386a96"], terminal: ["T", "Bus terminal/station", "#715737"],
    rail: ["R", "Rail station", "#68528b"], ferry: ["F", "Ferry terminal", "#226d74"],
    jeepney: ["J", "Jeepney/share taxi stop or terminal", "#52652c"]};
  var note = "Straight-line distances.";
  var ids = [], status, toggle, options;
  function el(tag, text, cls) {
    var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n;
  }
  function say(text) { if (status) status.textContent = text; }
  function get(url, signal) {
    return fetch(url, {signal: signal}).then(function (r) { if (!r.ok) throw new Error("Transport request failed"); return r.json(); });
  }
  function credit() {
    api.setOverlayCredit("transport", on && manifest
      ? 'Transport: <a href="https://download.geofabrik.de/asia/philippines.html" target="_blank" rel="noopener">OpenStreetMap via Geofabrik</a> (' + window.lcFormatDate(manifest.snapshot.slice(0, 10)) + ')' : null);
  }
  function renderCard() {
    var slot = document.querySelector("#lc-expanded-dialog .lc-transport-card") || document.querySelector(".lc-transport-card");
    if (!slot || !card) return;
    slot.hidden = false;
    slot.replaceChildren(el("h3", "Nearby transport"));
    if (card.q !== "facility" && card.q !== "building") {
      slot.appendChild(el("p", card.x == null || card.y == null ? "No map location for this listing yet, so nearby transport cannot be listed." : "Nearby transport is listed only when the exact location is confirmed.", "lc-small")); return;
    }
    if (!nearby) {
      var button = el("button", "Check nearby transport", "lc-btn"); button.type = "button";
      button.addEventListener("click", function () {
        button.disabled = true; button.textContent = "Loading nearby transport…";
        if (!on) { toggle.click(); return; }
        loadNearby().catch(function () { button.disabled = false; button.textContent = "Retry nearby transport"; });
      });
      slot.appendChild(button);
      slot.appendChild(el("p", note, "lc-small")); return;
    }
    var rows = nearby.centers[card.id];
    if (!rows) {
      slot.appendChild(el("p", "Nearby transport needs a data refresh for this center.", "lc-small")); return;
    }
    if (!rows.length) slot.appendChild(el("p", "No mapped stops or stations within 1.5 km. Missing stops do not mean no service.", "lc-small"));
    else {
      var list = el("ul");
      rows.forEach(function (row) {
        var type = modes[row.t][1], d = row.m === 0 ? "under 10 m" : row.m < 1000 ? "about " + row.m + " m" : "about " + (row.m / 1000).toFixed(1) + " km";
        list.appendChild(el("li", (row.n || type) + " · " + type + " · " + d));
      });
      slot.appendChild(list);
    }
    slot.appendChild(el("p", note, "lc-small"));
    slot.appendChild(el("p", "Transport: OpenStreetMap via Geofabrik (" + window.lcFormatDate(nearby.snapshot.slice(0, 10)) + "). ODbL.", "lc-small"));
  }
  // Separate card opt-in keeps all transport requests at zero before a reader asks.
  var nearbyPromise = null;
  function loadNearby() {
    if (nearby) { renderCard(); return Promise.resolve(); }
    if (!nearbyPromise) nearbyPromise = (manifest ? Promise.resolve(manifest) : get(base + "manifest.json"))
      .then(function (m) { manifest = m; return get(base + m.nearby); })
      .then(function (data) { nearby = data; renderCard(); })
      .catch(function (e) { nearbyPromise = null; throw e; });
    return nearbyPromise;
  }
  window.addEventListener("rcm:locator-card", function (e) { card = e.detail; renderCard(); });
  function remove() {
    if (popup) { popup.remove(); popup = null; }
    if (!map) return;
    ids.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
    if (map.getSource("transport")) map.removeSource("transport");
  }
  function layers() {
    if (!on || !manifest || !map || !map.getLayer("clusters")) return;
    if (!map.getSource("transport")) map.addSource("transport", {type: "vector", url: "pmtiles://" + manifest.tiles});
    Object.keys(modes).forEach(function (mode) {
      var spec = modes[mode], color = document.documentElement.getAttribute("data-shade") === "epaper" ? "#222222" : spec[2], point = "transport-" + mode, label = point + "-label";
      if (map.getLayer(point)) return;
      map.addLayer({id: point, type: "circle", minzoom: 15, source: "transport", "source-layer": mode,
        paint: {"circle-radius": ["case", ["has", "point_count"], 13, 8], "circle-color": color,
          "circle-stroke-color": "#ffffff", "circle-stroke-width": 2}}, "clusters");
      map.addLayer({id: label, type: "symbol", minzoom: 15, source: "transport", "source-layer": mode,
        layout: {"text-field": ["case", ["has", "point_count"], ["concat", spec[0], " ", ["to-string", ["get", "point_count_abbreviated"]]], spec[0]],
          "text-size": 10, "text-font": ["Noto Sans Regular"], "text-allow-overlap": true},
        paint: {"text-color": "#ffffff", "text-halo-color": color, "text-halo-width": 1}}, "clusters");
    });
    credit();
  }
  new MutationObserver(function () {
    if (!map || !on) return;
    Object.keys(modes).forEach(function (mode) {
      var id = "transport-" + mode;
      if (!map.getLayer(id)) return;
      var color = document.documentElement.getAttribute("data-shade") === "epaper" ? "#222222" : modes[mode][2];
      map.setPaintProperty(id, "circle-color", color);
      map.setPaintProperty(id + "-label", "text-halo-color", color);
    });
  }).observe(document.documentElement, {attributes: true, attributeFilter: ["data-theme", "data-shade"]});
  function initToggle() {
    var slot = document.getElementById("lc-transport-layers");
    if (!slot || document.getElementById("lc-layers").hidden || document.getElementById("lc-transport-toggle")) return;
    toggle = el("button", "Transport", "lc-chip"); toggle.id = "lc-transport-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false"); toggle.setAttribute("aria-controls", "lc-transport-options");
    options = el("div"); options.id = "lc-transport-options"; options.hidden = true;
    var legend = el("div", "", "lc-transport-legend"); legend.setAttribute("aria-label", "Transport legend");
    Object.keys(modes).forEach(function (mode) {
      var row = el("span"), icon = el("i", modes[mode][0]); icon.style.background = modes[mode][2]; icon.setAttribute("aria-hidden", "true");
      row.append(icon, document.createTextNode(modes[mode][1])); legend.appendChild(row);
      ids.push("transport-" + mode, "transport-" + mode + "-label");
    });
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    options.append(legend, el("p", "OpenStreetMap · Dec 1, 2026. Pins at zoom 15+. Transport coverage varies by area; missing stops do not mean no service.", "lc-pop-note"), status);
    var wrapper = el("div", "", "lc-layer"); wrapper.append(toggle, options); slot.appendChild(wrapper);
    toggle.addEventListener("click", function () {
      on = !on; renderCard(); generation++; var request = generation;
      toggle.setAttribute("aria-checked", String(on)); options.hidden = !on;
      if (controller) controller.abort();
      if (!on) { remove(); credit(); return; }
      say("Loading transport…");
      controller = new AbortController();
      (manifest ? Promise.resolve(manifest) : get(base + "manifest.json", controller.signal)).then(function (m) {
        if (!on || request !== generation) return;
        manifest = m; layers();
        loadNearby().catch(function () { say("Nearby transport could not load. Use the card to retry."); });
      }).catch(function (e) { if (e.name !== "AbortError" && request === generation) say("Transport could not load. Turn Transport off and on to retry."); });
    });
  }
  api.onLayers(function (m) {
    map = m; initToggle(); layers();
    if (map._rcmTransportWired) return;
    map._rcmTransportWired = true;
    map.on("sourcedata", function (e) { if (on && e.sourceId === "transport" && e.isSourceLoaded) say("Transport ready · " + window.lcFormatDate(manifest.snapshot.slice(0, 10))); });
    map.on("error", function (e) { if (on && e.sourceId === "transport") say("Transport tiles could not load. Turn Transport off and on to retry."); });
    Object.keys(modes).forEach(function (mode) {
      map.on("click", "transport-" + mode, function (e) {
        if (!on || !e.features.length) return;
        var centers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot"].filter(function (id) { return !!map.getLayer(id); });
        if (centers.length && map.queryRenderedFeatures(e.point, {layers: centers}).length) return;
        var f = e.features[0], p = f.properties;
        if (p.point_count) { map.easeTo({center: f.geometry.coordinates, zoom: Math.min(15, map.getZoom() + 2), duration: (matchMedia("(prefers-reduced-motion: reduce)").matches || document.documentElement.getAttribute("data-shade") === "epaper") ? 0 : 300}); return; }
        if (popup) popup.remove();
        popup = new window.maplibregl.Popup().setLngLat(f.geometry.coordinates)
          .setDOMContent(el("p", (p.name || modes[mode][1]) + " · " + modes[mode][1])).addTo(map);
      });
    });
  });
}());
