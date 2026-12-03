# Round 4 B5: basemap overzoom

The saved production style at `~/Downloads/Dialysis Locator/perf/style-2026-12-03/light.json` defines the Protomaps vector source with a PMTiles URL but no explicit `maxzoom`. The specified basemap ceiling is z14. Center selection previously retained any existing zoom, including z17–19, and cluster selection could zoom to 18. Missing/incorrect source metadata can therefore request nonexistent higher-zoom tiles instead of overzooming z14.

The finder now sets `maxzoom: 14` on owned R2 vector basemap sources in MapLibre's `transformStyle`, before sources are constructed. Optional clinic/population/transport sources are untouched. Center selection, cluster selection, and bounds fitting are capped at 16. The map can still be manually zoomed farther while overzooming existing tiles.

This is a confirmed configuration gap and a plausible cause of blank high-zoom views, not a verified reproduction of the real-iPad symptom. The live style request returned Cloudflare's block page. Chromium launch is denied by the sandbox's Mach bootstrap permissions; installed WebKit aborts on launch. Tile latency, rendered overzoom, and the real-device symptom remain unverified. No access-control workaround was attempted.

The gray-strip bug has an independent layout cause: the old map-container ResizeObserver resized only with a selected, located center, and skipped panel transitions. It now always resizes on container changes, with a second resize/recenter after finder drawer/panel transition completion.
