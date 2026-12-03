# PhilHealth GAMOT provider data

Run from the repository root with Python 3.13:

```sh
python3.13 tools/locator/gamot/build.py
python3.13 tools/locator/gamot/build.py --check
```

The builder reads only committed JSON under `data/locator/gamot/`. It is offline,
deterministic and has no third-party dependencies. `--check` checks exact output
bytes and validates record counts, IDs, coordinates, precision and contacts.
It never updates source data, caches or outputs.

## Source refresh

The accredited-facilities page links to `GAMOT.pdf`; check both the page date
and the date printed inside the PDF before refreshing. The September 30, 2026
edition has 138 pages and 3,483 numbered entries. `source.json` records its URL,
SHA-256, dates and heading/page audit. The original PDF is not redistributed.
Download a fresh PDF only when access is allowed; stop on access restrictions.

`extract.py /path/to/GAMOT.pdf` requires `pdfplumber` in the Python 3.13
environment. It reads ruled table cells, joins visual line wraps with a space,
and keeps source spelling. It checks contiguous source numbering. Round 4 retains published facility telephone and email columns verbatim. The PDF has no separate
facility-subtype column: `facility_type` is null for every record. SEC and
EXPIRE DATE are preserved as published, without claiming current accreditation.

`geocode.py --cache /path/to/geocoding_cache` refreshes the committed geocode
audit using existing `tools/locator/geocoding` pipeline outputs and the shared
Downloads cache. It makes **zero network requests**, so parallel runs do not
compete for the Nominatim request budget. Shared caches are read-only. It uses
an exact facility-name, city and street match for reviewed precise points;
province-constrained cached municipality polygons for approximate centroids;
and strictly matching cached town/city points when available. Spelling aliases
apply only to matching, never to published fields. Unresolved or ambiguous
localities retain null coordinates. Review geocodes before building.

## Output contract and UI integration

Both outputs have `{meta, records}` envelopes. The full records are objects;
the compact index rows are `[id, name, city, "gamot", province, region, address]`. IDs use a truncated
SHA-256 of published name/address/city/province/region, stable across input
reordering. An identical duplicate row gets an occurrence suffix. Source rows
3248 and 3249 are identical and both remain present; do not silently drop them.
Legacy full and index fingerprinting is handled by the page builder.

`ukey` lowercases the name, deletes punctuation (including underscores),
collapses whitespace, repeatedly removes trailing legal suffix words
`inc/incorporated/corp/corporation/co/company/ltd/limited/llc`, and appends
`|` plus the lowercased published city. Unicode letters are preserved. Use this
exact normalization for YAKAP/GAMOT cross-type matching. `ukey_ambiguous: true`
means the name/city key repeats in GAMOT; it is insufficient for automatic pin
merging because several pharmacy branches can share a name within one city.
Require address/location verification before merging ambiguous matches.

`pr: "p"` means a reviewed facility/building/street point; `pr: "a"` means an
approximate locality centroid or town/city point; null means no coordinates.
Approximate points get no distance estimates. Keep unlocated records searchable.
Render null published fields as "Not published." Contact values are null only where the source cell is empty.

Use the required GAMOT card wording:
"PhilHealth GAMOT provider. Contact the facility to confirm dispensing
requirements and medicine availability."
Do not infer stock, particular medicines or YAKAP membership.

Source region/province headings are intentionally unchanged. The document puts
Rizal under `NATIONAL CAPITAL REGION & RIZAL`, Batangas under `REGION IV-B`,
and uses city headings in its province position for some independent cities.
These are source groupings, not corrected administrative geography.

Geographic reuse: municipality geometry is from Philippines JSON Maps v1.1.1,
MIT, copyright James Faeldon (notice in `data/locator/gamot/geo-license.txt`).
Reviewed locator/Nominatim points are derived from OpenStreetMap, ODbL 1.0,
© OpenStreetMap contributors. Preserve that attribution when displaying points.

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
legacy `published-records.json` official fields are synchronized. Stable record
IDs are preserved despite source corrections; the builder prefers the shared
service pipeline. See `../ROUND6-DATA.md` for facility links and lazy payloads.
