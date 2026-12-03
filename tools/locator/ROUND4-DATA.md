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

## Round 4 follow-up: final rendered pins

Use `audit_rendered_coordinates.py --population <population-folder> --reports
/tmp/locator-r4-reports --fix`, then run the HD, YAKAP, GAMOT, local-assistance,
and national-assistance data builders. Never run the page builder as part of this
workflow; notify the page owner when the fingerprinted HD filename changes.
`data/locator/coordinate-fixes.json` retains offline reviewed anchors by stable
ID. All five builders apply it. Verified phone-confirmed address updates take
precedence in the HD/PD/transplant builder. Fallbacks are approximate, never
building locations. No personal confirmation fields are emitted.

The audit reads the actual compact national/region coordinates and cross-checks
lazy details after five-decimal rounding, plus the final HD/PD/transplant and
assistance shards. It fails unresolved municipality matches in
`test_rendered_coordinates.py --population <population-folder>`.
It uses the supplied full-resolution PSA/HDX land mask and admin3 polygons.
For an invalid fallback, use the pole of inaccessibility on the largest land
component intersected with its municipality, and validate again after rounding.
A MultiPolygon representative point can sit on a tiny detached islet: uncertain
anchors on those components move to the principal land component too. This is
a conservative navigation anchor, not evidence of the facility's street address.
No independent coastline is supplied in the population directory; reefs and
small islands present in HDX may be absent on the basemap. Cluster bubbles are
computed averages and are not facility coordinates; their positions are outside
this data-only regression contract.
