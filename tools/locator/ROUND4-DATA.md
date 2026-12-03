# Round 4 data workflow

Run the extractors with the official YAKAP.pdf and GAMOT.pdf, then restore the
existing coordinates by stable ID (YAKAP) or the unchanged identity hash (GAMOT).
Extraction transcribes all eight source columns. Facility telephone/email are
published directory contacts. No submitted sender information is retained.

Run `audit_coordinates.py --population <population-folder> --reports <folder>`
with Shapely and pyshp installed. It uses the supplied HDX admin3 polygons and
PSA/HDX land mask. Ambiguous municipality names are listed for review. Approximate
fallbacks use a polygon centroid, or an interior point if the centroid is outside
municipal land. Then run `yakap/build.py` and `gamot/build.py` (not the page builder).

`report_round4.py --reports <folder> --before-yakap <snapshot.json>
--before-gamot <snapshot.json>` regenerates the fill-rate report, approximate pin
counts, and `activation-sizes.json`. Before snapshots are the source JSON files
before re-extraction. Run `test_round4_data.py` and `test_search_scope.cjs` afterward.

Compact index positions remain ID/name/city/province/region/lon/lat/precision,
with city/province/region dictionary references. Quick-call landlines retain the
prior small activation payload; full published telephone and email values load
with details. Hidden-type search indexes retain explicit city/province/region.
No eager loader or page output changes are part of this data work.

UI integration: hydrate the hashed detail shard on panel open, display `a`,
`phone`, `email`, `accredited_until`, and `sector`; preserve null as Not published.
The current matcher is exercised read-only by `test_search_scope.cjs`. For a
recognized geographic query, restrict matches to municipality/province/region;
rank city/province first using `locationRank`. The source spelling is also in
`source_spelling` on details, and original builder inputs remain unchanged in case.
