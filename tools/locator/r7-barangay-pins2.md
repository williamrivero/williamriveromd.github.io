# Round 7 barangay pins, second pass

The scratch pass was not limited to NHFR matches: it also matched address phrases. Both San Perfecto IDs were explicitly unresolved as `municipality ambiguous/unmatched`. Its city-only crosswalk could not distinguish San Juan with the published province grouping “San Juan City.” The publishing overlay only consumed that static prepared move list; it never revisited unresolved addresses.

Added an offline address fallback in the NHFR builder using the existing municipality resolver, COD-AB/PSGC barangay names and representative land points. It requires a single matching barangay in the resolved municipality, the old point inside that municipality, and the replacement point inside the same municipality with `inside_barangay=true`. Numeric barangays require an explicit barangay prefix. Ambiguous, unmapped, wrong-municipality, and better pins remain unchanged. OSM and center-confirmed precision values now receive the same explicit protection as their source-kind equivalents.

Additional moves beyond the first pass:

| Type | Records |
| --- | ---: |
| YAKAP | 124 |
| GAMOT | 197 |
| TB-DOTS | 97 |
| Hemodialysis | 2 |
| PD / transplant | 0 |
| National / local assistance | 0 |
| Other NHFR services | 0 |
| Total | 420 |

`tb-0895`, facility `ph-07790`, now uses San Perfecto (`PH1307405017`): longitude **121.02351150669139**, latitude **14.6032659520001**, precision **barangay**, label **Approximate: barangay center**. Its published street-plus-barangay address is retained; a street address does not establish street coordinates. `yk-1487` receives the same barangay center but retains its separate ID and facility `ph-01487`.

All new decisions, including original coordinates and precision, are in `data/locator/nhfr/address-pin-moves.json`. They are revalidated on rebuild, including reproducibility checks. No Google lookup, new geocoding, UI edit, page build, sitemap/patch script, commit, or push was used. Report saved here because Downloads is outside the writable sandbox roots.

Validation: all 23 current `tools/locator/test_*.cjs` files passed with `NODE_PATH=/tmp/locator-perf/node_modules` (the changing UI palette assertion passed on rerun without any UI edit by this job). All six Python test files passed, including eight barangay regression tests. All 17,025 rendered locations pass supplied land and own-municipality checks, including compact/region/detail coordinate parity. NHFR, FDC, YAKAP, GAMOT, TB-DOTS, and local-assistance reproducibility checks pass. National assistance was rebuilt offline. `build_locator.py` was not run.

Both assistance builders now consume reviewed barangay pins after coordinate overrides; neither has a newly eligible address in this snapshot. All mapped hospital/laboratory/blood/ambulance records already have barangay precision; unmapped records remain unmapped. The fallback does not infer street coordinates from street text.

The full Google-value audit initially flagged two independently published mobile numbers because their PhilHealth source fields contain slash-separated lists and phone normalization emits individual entries. The audit now compares whole-number list members from independent official source fields, with a regression test; it never exempts a value using a generated payload.

Final full source-value audit passes across 8,646 shipped files. Counts and activation-size reports were rebuilt from the final generated data. `git diff --check` passes. Work remained on `feature/dialysis-locator`; no commit or push was made, and no UI file, sitemap/patch script, main branch, or other worktree was touched by this job.
