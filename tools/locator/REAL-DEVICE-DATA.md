# Real-device data handoff (December 3, 2026)

## Cebu UI fix (assets intentionally not edited by this data job)

The current `indexGeography()` registers only complete normalized labels:
`cebu province`, `cebu city`, etc. It does **not** register `cebu`. Therefore
`matches()` and the hidden-type index search fall back to names/addresses for
this query. The older `test_search_scope.cjs` manually seeds `cebu` and masks
this recognition problem. `test_real_device_data.cjs` uses the production
indexer on actual decoded compact records, then tests the proposed fix.

In `assets/locator.js`, replace `indexGeography()` with this implementation:

```javascript
function indexGeography(c) {
  [c.c,c.m,c.p,c.r].filter(Boolean).forEach(function(value) {
    var full = expand(value);
    geographicNames.add(full);
    var base = full.replace(/\b(?:province|city)\b/g, " ").replace(/\s+/g, " ").trim();
    if (base) geographicNames.add(base);
  });
}
```

Also register the geography of lazy hidden search-index rows before evaluating
whether a query is geographic: array rows use city `[2]`, province `[4]`,
region `[5]`. Register the entire index before matching any row. Retain the
existing geographic branch in `matches()` and the hidden-index matcher:
recognized location queries search only municipality/city, province and region,
not the address, name or `searchAddresses`. This must also remain true after
`loadDetails()` hydrates and rebuilds `_h`. Do not delete valid published
addresses or move valid non-Cebu pins to make search pass.

The three false matches are address `a` (also `_publishedAddress`/`s` after
normalization, or lazy-index `[6]`):

| ID | Facility | Exact rendered address |
|---|---|---|
| yk-1086 | Luzviminda Health Center | Luzon St cor Cebu St Brgy 558 |
| yk-1517 | City Government of Taguig / Pitogo Health Center | 502 Cebu St, Brgy Pitogo |
| yk-3688 | President Roxas Provincial Community Hospital | New Cebu |

Their actual city/province fields are Sampaloc, Manila / City of Manila;
Taguig / Taguig City; and President Roxas / North Cotabato. The third pin is
not a Davao facility. None is a Cebu coordinate bug. Exact final compact
coordinates and shard paths are in `/tmp/locator-r4-reports/cebu-false-matches.csv`.

## Alcantara UI fix

The PDF page 102 row 2673, source extraction, generated full record and hashed
shard all publish `alcantaracebu.rhu@gmail.com` and
`(0922) 513-9386 / (032) 473-9328`. No extraction repair is needed. On panel open,
await `loadDetails(c)` before rendering contact/missing labels, and rerender
from that hydrated record (or display Loading details until it resolves).
Never treat compact activation rows as the published email/phone source.
Full rates and source evidence: `/tmp/locator-r4-reports/real-device-data-audit.md`.

## Build-time counts contract

Run service builders first, then `python3 tools/locator/build_counts.py`.
`--check` validates both copies. Small page-config JSON is generated at
`kidney-care/data/build-counts.json` and retained at `data/locator/build-counts.json`.
The page builder can embed this config to avoid a new initial request.

- `services.gamot.records`: 3,483 nationwide published provider rows.
- `services.gamot.by_region`: counts keyed by published administrative region.
- `services.gamot.by_activation_region`: NCR 418, Luzon 1,594, Visayas 651,
  Mindanao 820 (activation groups, not administrative regions).
- `services.gamot.distinct_published_identities`: 3,482; repeated official row
  retained, not evidence for runtime name/city merging.
- YAKAP has the same fields under `services.yakap`.
- `services.assistance.records`: 42 accepted office records (partial coverage).
- `services.assistance.by_subtype`: DSWD 3, PCSO 1, Malasakit 28, CSWDO 7,
  mayor 2, district 1. Runtime calls the source subtype `district` congressional.
- Assistance also exposes `national_records` 32, `local_records` 10,
  `standalone_pins` 26, `hospital_badges` 7, `lookup_only` 9.

Both service compact national payloads and `*-first.json` manifests also expose
`counts.records`, `counts.by_region`, `counts.by_activation_region`.
Use build-time counts for hero/source totals; loaded filtered chip counts must
count displayed cards and say "in this view". Assistance is partial coverage,
not a nationwide total; lookup-only offices and hospital badges are not extra
standalone map pins. A loading label belongs before activation completes.

## Reproduction

```sh
python3 tools/locator/yakap/build.py
python3 tools/locator/gamot/build.py
python3 tools/locator/assist-local/build.py
python3 tools/locator/financial-assistance/build.py
python3 tools/locator/build_counts.py
python3 tools/locator/report_activation_sizes.py
python3 tools/locator/report_real_device_data.py --reports /tmp/locator-r4-reports
node tools/locator/test_real_device_data.cjs
```

No commits, pushes, page-template edits, or asset edits are part of this job.
The regression validates the **proposed** alias fix plus current production
compact decoding/hydration; it does not claim the UI fix has been installed.
