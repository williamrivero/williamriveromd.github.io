# Local financial-assistance pilot

Build with `python3.13 tools/locator/assist-local/build.py`; check without writes or network access with `python3.13 tools/locator/assist-local/build.py --check`.

The source of truth is `data/locator/assist-local/records.json` (reviewed factual extracts), `lgus.json` (all 63 pilot LGUs), and the adjacent provenance/audit JSON files. Edit reviewed records directly when new evidence is available. `seed_records.py` reproduces the initial reviewed extract and its single explicitly approved OSM match; it is not a general scraper. `review_sources.py` was the initial checksum review; do not use it to retry blocked sources.

Generated files are unfingerprinted. Full JSON has `meta`, `records`, and `lookup`. Search JSON is an array of `[id,name,city,"assist-local",province,region,address]` rows. `lookup[].offices` contains record IDs, not additional national-assistance records. Every LGU has a row, including empty arrays. No office listing means no office verified in this extract, not no assistance available. All subtype coverage is partial or not verified, never complete.

`elig` is the LGU or district name; render “For residents of [elig]” and retain service-specific assessment requirements. A published referral/social-case-study service is not a promise of cash assistance. Show `svc_url` with “Published medical-assistance service”; otherwise show “Office contact — assistance unconfirmed.” Display `meta.notice` on every local-office card. Null fields read “Not published.” `loc_verified` establishes office-address evidence; it does not authorize coordinates inferred from generic city hall. Map only paired nonnull coordinates. The approved Pasig point is the published Bahay Aruga CSWDO building on Caruncho Avenue, not the similarly named Molave Street social facility. No precise desk entrance is claimed.

NCR has no province (null). Angeles is included in the Pampanga geographic pilot, while remaining a highly urbanized city. Pilot spelling follows the existing cached PSGC-derived list; the municipality labeled Bulacan is also known as Bulakan. No boundary geometries or LGU centroid pins are included.

The source review encountered PSA and two LGU HTTP 403 responses, two direct TLS-validation failures, and an Overpass 502. No certificate checks were disabled and no access restriction was bypassed. The San Jose del Monte district record uses indexed official text only for office existence; its current application location and service remain unverified. Mabalacat is not listed because its charter could not be retrieved directly. Reports for the coordinator are `/tmp/kc-reports/assist-local.md` and `/tmp/kc-reports/sources-assist-local.md`; merge the latter into `data/locator/SOURCES.md` before publishing. The UI owner controls preview/public feature flags.

Search-scope audit (December 3, 2026): the first four index columns remain
compatible; province, region, and published address are now appended so lazy
and full searches have the same published geographic fields. Nulls and source
spelling are preserved. Rebuild with the command above, then run
`node tools/locator/test_search_scope.cjs`. Cebu Street in Manila/Taguig and
New Cebu in President Roxas are legitimate address matches, not shifted PDF
columns; the UI must distinguish these from city/province matches. Source
headings for independent cities are not silently replaced with Cebu province.
