# Round 4 follow-up: final-coordinate data audit

- PASS: 8,602 emitted facility locations on supplied land and inside their municipality; no unresolved matches.
- Audited service counts: HD 1,012; PD 58; transplant 30; YAKAP 4,059; GAMOT 3,433; local assistance 1; national assistance 25 (PD/transplant overlap).
- New fixes: HD 1; PD 0; transplant 0; YAKAP 42; GAMOT 28; local/national assistance 0. Every replacement is approximate.
- One HD point was outside Marikina; 70 municipality fallbacks were on detached polygon components and now use a pole of inaccessibility on the principal land component. Valid barangay/street/precise points were preserved.
- Likely Negros sea pin: yk-2130, Rural Health Unit Cagayancillo, Palawan: 9.61120, 121.01026 → 9.57323, 121.18857. The old fallback lies on an HDX detached islet polygon (about 1.27 km²), so the earlier containment test passed. Source/compact coordinates differed only by rounding; no GAMOT/assistance drift was found. Identification remains tentative without the iPad-selected ID or screenshot.
- Inputs: full-resolution supplied PSA/HDX areas_full.geojson and admin3 shapefile; no independent coastline was present in the population directory. Small island/reef outlines can differ from the basemap. Cluster bubbles are generated averages, outside the facility-coordinate contract.
- Rebuilt HD/PD/transplant, YAKAP, GAMOT, local and national assistance; refreshed activation-sizes.json. Cached approved national points are retained as an offline builder input, preventing missing external cache files from dropping the 25 offices.
- PASS: final land/municipality regression, compact/region/detail parity, data-field/address tests, Cebu search tests, and HD/YAKAP/GAMOT/local builder freshness checks.
- Reports: /tmp/locator-r4-reports/fixed-coordinates.csv (fix_kind column, 127 prior correction events + 71 follow-up events), final-coordinate-audit.json. Downloads is outside writable roots.
- PAGE HANDOFF: regenerate the page/config with its builder to reference kidney-care/data/fdc.7c8fe3f49a.json; the page currently references the old fingerprint. This data job did not edit assets or the page template. No commit or push.
