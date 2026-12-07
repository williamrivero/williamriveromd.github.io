/* Provinces & regions layer (Dec 7 2026, Dr. Rivero): region and province outlines with names, from
   faeldon/philippines-json-maps v1.1.1 (PSGC 3Q 2026, MIT), built by tools/locator/boundaries/build_boundaries.py into one
   static file (CFG.boundaries.data). Nothing is requested until the reader turns the layer on. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent), conf = CFG.boundaries;
  if (!conf || !conf.data) return;
  var on = false, data = null, loading = null, map = null, toggle = null, status = null;
  var IDS = ["bd-prov-line", "bd-reg-line", "bd-prov-label", "bd-reg-label"];
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function dark() { return /\bdark\b/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function epaper() { return document.documentElement.getAttribute("data-shade") === "epaper"; }
  function pal() {
    if (epaper()) return {reg: "#111111", prov: "#555555", text: "#111111", halo: "#ffffff"};
    return dark() ? {reg: "#c4b5fd", prov: "#a5b4c8", text: "#e2e8f0", halo: "#0f1520"} : {reg: "#5b21b6", prov: "#64748b", text: "#3b2a6b", halo: "#ffffff"};
  }
  function say(t) { if (status) status.textContent = t; }
  function before() { return ["lm-clusters", "fa-clusters", "cluster-shadow", "clusters"].filter(function (id) { return map.getLayer(id); })[0]; }
  function remove() { if (!map) return; IDS.forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); }); }
  function credit() {
    api.setOverlayCredit("boundaries", on ? 'Boundaries: <a href="https://github.com/faeldon/philippines-json-maps" target="_blank" rel="noopener">philippines-json-maps</a> (PSGC 3Q 2026, MIT)' : null);
  }
  function layers() {
    if (!on || !data || !map || !map.getLayer("clusters")) return;
    remove();
    if (!map.getSource("bd-shapes")) map.addSource("bd-shapes", {type: "geojson", data: data.shapes});
    if (!map.getSource("bd-labels")) map.addSource("bd-labels", {type: "geojson", data: data.labels});
    var p = pal(), b = before(), font = map.getStyle().layers.filter(function (l) { return l.layout && l.layout["text-font"]; })[0];
    font = font ? font.layout["text-font"] : ["Noto Sans Regular"];
    map.addLayer({id: "bd-prov-line", type: "line", source: "bd-shapes", filter: ["==", ["get", "k"], "province"], minzoom: 5,
      paint: {"line-color": p.prov, "line-width": ["interpolate", ["linear"], ["zoom"], 5, 0.6, 10, 1.4], "line-dasharray": [3, 2], "line-opacity": 0.9}}, b);
    map.addLayer({id: "bd-reg-line", type: "line", source: "bd-shapes", filter: ["==", ["get", "k"], "region"],
      paint: {"line-color": p.reg, "line-width": ["interpolate", ["linear"], ["zoom"], 4, 1.2, 10, 2.6], "line-opacity": 0.85}}, b);
    map.addLayer({id: "bd-reg-label", type: "symbol", source: "bd-labels", filter: ["==", ["get", "k"], "region"], maxzoom: 7.5,
      layout: {"text-field": ["get", "n"], "text-font": font, "text-size": 12, "text-max-width": 9, "text-transform": "uppercase", "text-letter-spacing": 0.04},
      paint: {"text-color": p.reg, "text-halo-color": p.halo, "text-halo-width": 1.6}}, b);
    map.addLayer({id: "bd-prov-label", type: "symbol", source: "bd-labels", filter: ["==", ["get", "k"], "province"], minzoom: 7.5, maxzoom: 11,
      layout: {"text-field": ["get", "n"], "text-font": font, "text-size": 12.5, "text-max-width": 8},
      paint: {"text-color": p.text, "text-halo-color": p.halo, "text-halo-width": 1.6}}, b);
    say("Region outlines are solid; province outlines are dashed. Zoom in to see province names.");
  }
  function load() {
    if (data) return Promise.resolve(data);
    if (!loading) loading = fetch(conf.data).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) { data = d; return d; }).catch(function (e) { loading = null; throw e; });
    return loading;
  }
  function initToggle() {
    var slot = document.getElementById("lc-boundary-layers");
    if (!slot || document.getElementById("lc-bd-toggle")) return;
    toggle = el("button", "Provinces & regions", "lc-chip"); toggle.id = "lc-bd-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false");
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    var wrapper = el("div", "", "lc-layer"); wrapper.append(toggle, status); slot.appendChild(wrapper);
    toggle.addEventListener("click", function () {
      on = !on; toggle.setAttribute("aria-checked", String(on)); credit();
      if (!on) { remove(); say(""); return; }
      say("Loading boundaries...");
      load().then(layers).catch(function () { say("Boundaries could not load. Turn the layer off and on to retry."); });
    });
  }
  new MutationObserver(function () { if (on) layers(); }).observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade", "data-theme"]});
  api.onLayers(function (m) { map = m; initToggle(); layers(); });
})();
