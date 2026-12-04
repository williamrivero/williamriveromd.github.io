# YAKAP provider data

Build with Python 3.13 (standard library only):

```sh
python3.13 tools/locator/yakap/build.py
python3.13 tools/locator/yakap/build.py --check
```

Both generated files contain `{meta,records}`. The full file has named records;
the compact index has `[id,name,city,"yakap",province,region,address]` rows. The legacy full file and index are fingerprinted by the page builder.
`data/locator/yakap/records.json` is the committed source of truth. The builder
has no network access and does not need the original PDF or geocoding cache.

To refresh, download only the PDF linked from PhilHealth's accredited-facilities
page, checking for a newer version first. `extract.py PDF_PATH` requires
`pdfplumber`; `geocode.py --cache PATH` requires `shapely` and reads the existing
locator `boundaries_hires` cache. Install these preparation dependencies in a
separate environment; do not commit dependencies. Run both with Python 3.13,
then reconcile the count/date assertions and metadata before building.
Extraction preserves existing IDs for unchanged name/address/city/province
identities and allocates new IDs above the previous maximum. Review identity
changes manually when a provider moves or changes its published name.

Extraction joins wrapped cell lines with spaces and retains source spelling.
`source_number` and `source_page` locate each original entry. `sector` is the
published SEC code (G/P); `category` is null because no separate category is
published. `accredited_until` retains the PDF's date format. Round 4 contact extraction
retains the published facility telephone and email columns verbatim. Missing fields
are JSON null; the consuming UI must display "Not published."

Geocoding is offline and approximate throughout. It uses exact normalized city
names, official parenthetical aliases, province/region constraints, expanded
GEN./PRES. abbreviations, and the Baliuag/Baliwag and Ozamis/Ozamiz aliases.
It reuses the FDC geocoding pipeline's PSGC province crosswalk and cached
PSGC boundaries. Source headings are preserved even when erroneous (Batangas
is printed under REGION IV-B); geography is constrained to Batangas for those
records. Explicit PSGC province constraints handle NCR cities, Basilan,
Maguindanao's two provinces, and Sulu's region change. No fuzzy typo repair.
Municipality polygon centroids are used where inside the boundary; otherwise
an interior representative point is used. Manila districts share the union of
Manila's submunicipality boundaries. Rounded points are checked inside the
boundary. `geocoding.json` records every located ID's PSGC code and method,
cache/crosswalk checksums, and all unresolved city/province groups.

All located records have `pr:"a"`: label them approximate and do not show
distance estimates. Unresolved records have x/y/pr null and remain searchable.
No network geocoding requests are made. No dialysis, specialist, test, or
facility-specific service claims are derived from this list.

The PDF and extraction intermediates are not retained in this owned directory;
`source.json` preserves the URL, SHA-256, document date, count, and headings.
PhilHealth's disclaimer allows educational/informational reproduction.

Search-scope audit (December 3, 2026): the first four index columns remain
compatible; province, region, and published address are now appended so lazy
and full searches have the same published geographic fields. Nulls and source
spelling are preserved. Rebuild with the command above, then run
`node tools/locator/test_search_scope.cjs`. Cebu Street in Manila/Taguig and
New Cebu in President Roxas are legitimate address matches, not shifted PDF
columns; the UI must distinguish these from city/province matches. Source
headings for independent cities are not silently replaced with Cebu province.

Activation format (December 3, 2026): the full archival JSON and existing search
index remain unchanged. `<type>-compact.json` v1 uses one sorted `strings`
dictionary for city/province/region and rows
`[id,name,cityIndex,provinceIndex,regionIndex,x,y,precision,phone?]`.
Type is stored once in the envelope; coordinates have five decimal places.
`<type>-first.json` contains metadata, 64 content-addressed detail filenames,
and four region filenames (NCR, Luzon, Visayas, Mindanao). It contains no rows.
The locator fingerprints this manifest, fetches the nearest region on activation,
paints each type independently, then fetches remaining regions during idle time.
Both primary-care requests start together; no optional request precedes activation
(except search indexes requested explicitly by searching). Addresses remain in
the lazy search index, including the Cebu location-field scope behavior.

Details use unsigned 32-bit FNV-1a over the ASCII record ID, modulo 64. Each
shard has `{records:[full published records]}` and a content hash in its filename.
Fetch on first card open, cache successful shard promises in memory, and retry
failed requests on reopen. Preserve ambiguous branch identities until published
addresses can be verified; connected help retains the Possible match label.
The card reserves a 560px scrolling details viewport with Loading details;
Call uses compact phone and Directions are available immediately from coordinates.
The source page/entry and accreditation date stay available in loaded details.
`--check` validates every generated regional file, manifest and detail shard.
Builder reports include raw and deterministic gzip bytes for every output.
Run `node tools/locator/test_compact.cjs` for full/regional field parity, stable
sharding and on-open cache checks, alongside all existing locator tests.

Gzip reports use Python gzip level 9 with mtime=0, not the CDN compression
configuration. `tools/locator/activation-sizes.json` records the measured build
snapshot; the prior supplied YAKAP network profile was 174,706 gzip bytes.

Reviewed address overrides are applied after approximate coordinate fixes and display casing.
OSM street/building matches use `pr:"p"` and retain explicit `precision`, source,
label, checked date, and ODbL attribution. Original PDF address stays in
`source_spelling.a`. Compact rows may append a null phone slot and a provenance
object at index 9 so location labels appear before lazy details load.
No verifier or sender fields are shipped. HD/PD/transplant still require NHFR
or center-confirmed pins. Validate with `check_address_overrides.py` and the
final rendered land/municipality check before release.

Round 6: `official-records.json` is the canonical reconciled workbook input. The
legacy PDF extraction `records.json` also has its official fields synchronized;
existing IDs and independent geocoding/OSM overrides are retained. The builder
prefers the shared official service pipeline. See `../ROUND6-DATA.md`.
