# Hotels, landmarks & more layer and street search

ODbL data: © OpenStreetMap contributors, via the Geofabrik Philippines extract (the Transport layer's file).
See `data/locator/SOURCES.md`, "Hotels, landmarks & more, and street search", for inclusion rules, counts and gaps.

```sh
python3 -m venv work/landmarks/venv
work/landmarks/venv/bin/pip install osmium shapely
work/landmarks/venv/bin/python tools/locator/landmarks/build_landmarks.py work/transport/philippines-latest.osm.pbf
python3 tools/locator/build_locator.py      # picks the newest dated folders and fingerprints assets/locator-places.js
```

Output (a new snapshot writes a new dated folder; never overwrite a published one with different data):

- `kidney-care/data/landmarks/<date>/manifest.json` and `<x>_<y>.json` grid cells (0.25°): rows
  `[kind, name, lon, lat, "barangay, city", phone?, website?]`. Kind codes are listed in the manifest.
- `kidney-care/data/places/<date>/manifest.json` and `<ab>.json` / `<abc>.json` name shards: streets
  `[name, locality, lon, lat]` and landmarks `[name, locality, lon, lat, kind]`.

Browser module: `assets/locator-places.js` (search suggestions under the search box, the Layers switch, the
"Places to stay nearby" card section). It talks to `locator.js` only through `RCMLocator.onLayers`, `setOverlayCredit`,
`map()` and `nearPlace({x, y, label})`, which lists centers within 25 km of the chosen street or landmark, like Near me.
Nothing is requested until the reader types three letters, turns the layer on, or taps the card button.
Map groups (H places to stay, L landmarks, Rx pharmacies, B banks & ATMs, S supermarkets & markets, P parking) are
checkboxes under the one Layers switch; only H and L start on.
Remove the dated folders' predecessors only after the page no longer points at them.
