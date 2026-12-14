/* Opt-in map layer; no requests at evaluation. */
window.RCMLocatorPopulation = function(context) {
  function popPalette() {
    var {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG} = context();
    var shade = document.documentElement.getAttribute("data-shade");
    if (shade === "epaper") return ["#f2f2f2", "#cfcfcf", "#a3a3a3", "#757575", "#404040"];
    if (isDark() && shade !== "dim") return ["#2b323a", "#414b56", "#5f6b78", "#8794a1", "#b8c2cc"];
    return ["#eef1f4", "#d0d6dc", "#a7b0ba", "#78848f", "#4a5560"];
  }
  function popColor() {
    var {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG} = context();
    var palette = popPalette(), ratio = popMode === "ratio";
    var breaks = ratio ? [70000, 100000, 150000, 250000] : [300000, 600000, 1000000, 1500000];
    var expr = ["step", ["coalesce", ["get", ratio ? "people_per_clinic" : "pop2024"], 0], palette[0]];
    breaks.forEach(function (value, i) { expr.push(value, palette[i + 1]); });
    return expr;
  }
  function popHatch() {
    var {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG} = context();
    var dark = isDark(), data = new Uint8Array(8 * 8 * 4);
    for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) {
      var i = (y * 8 + x) * 4, line = (x + y) % 8 < 2;
      var gray = dark ? (line ? 185 : 75) : (line ? 110 : 220);
      data[i] = data[i + 1] = data[i + 2] = gray; data[i + 3] = 255;
    }
    return { width: 8, height: 8, data: data };
  }
  function paintPopulation() {
    var {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG} = context();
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
    map.setPaintProperty("pop-outline", "line-color", isDark() ? "#9aa5b0" : "#5f6a75");
  }
  function overlayBefore(kind) { var api = window.RCMLocator; return api && api.overlayBefore ? api.overlayBefore(kind) : "clusters"; }
  function populationLayers() {
    var {$, popRanges, popMode, popOn, map, esc, isDark, setLayerFilter, CFG} = context();
    if (!popOn || !map.getLayer("clusters")) return;
    if (!map.getSource("pop")) map.addSource("pop", { type: "vector", url: "pmtiles://" + CFG.population });
    if (!map.hasImage("pop-hatch-image")) map.addImage("pop-hatch-image", popHatch());
    if (!map.getLayer("pop-fill")) {
      map.addLayer({ id: "pop-fill", type: "fill", source: "pop", "source-layer": "areas",
        paint: { "fill-color": popColor(), "fill-opacity": 0.5 } }, overlayBefore("fill"));
      map.addLayer({ id: "pop-hatch", type: "fill", source: "pop", "source-layer": "areas",
        filter: ["==", ["get", "hd_clinics"], 0], paint: { "fill-pattern": "pop-hatch-image", "fill-opacity": 0.6 } }, overlayBefore("fill"));
      map.addLayer({ id: "pop-outline", type: "line", source: "pop", "source-layer": "areas",
        paint: { "line-color": "#5f6a75", "line-width": 0.6, "line-opacity": 0.65 } }, overlayBefore("line"));
    }
    paintPopulation();
  }
 return {popPalette, popColor, popHatch, paintPopulation, populationLayers};
};
