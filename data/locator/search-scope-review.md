# Search-scope audit — December 3, 2026

Root cause: `assets/locator.js` `normalizeOptional()` copies the published
address to `s`; `hay()` combines name/address/city/province/region into one
string; `matches()` uses token-prefix matching (`indexOf(" " + token)`),
without field attribution or location ranking. Searching Cebu therefore
legitimately matches Cebu Street in Sampaloc and Taguig. This is not an
extraction-column shift and no alias adds Cebu. Do not remove source addresses.

Reproduction: `node tools/locator/test_search_scope.cjs` executes the actual
`fold`, `ALIASES`, `expand`, `hay`, and `matches` read-only against full data.
It prints every Cebu match outside published city/province fields, with its
matching field. The full/index parity tests exercise the proposed policy,
not an already-fixed production UI. Independent-city headings are retained;
Mandaue and Lapu-Lapu are Cebu-area facilities whose source province field
is the city name, so name/address matches must remain available and labeled.

Data correction: all three optional builders now emit
`[id,name,city,type,province,region,address]`. Existing first-four-column
consumers remain compatible. Previously the compact index omitted province,
region and (without the separate UI-built sidecar) address. Do not regenerate
fingerprints manually: the UI owner must run the page builder to adopt the new
indexes. Original PDF spelling, identifiers, contacts and geocodes are unchanged.

## Exact proposed UI patch (UI owner applies; not applied by this run)

File: `assets/locator.js`. Add after `hay()`:

```js
function searchScope(c, tokens) {
  var fields = {city:c.c || c.m, province:c.p, region:c.r,
    name:c.n, address:c._publishedAddress || c.s || c.a};
  var matched = Object.keys(fields).filter(function(k) {
    var text = " " + expand(fields[k]);
    return tokens.every(function(t) { return text.indexOf(" " + t) >= 0; });
  });
  return {fields:matched, rank:matched.some(function(k) {
    return k === "city" || k === "province";
  }) ? 0 : matched.indexOf("region") >= 0 ? 1 : 2};
}
```

In `compute()`, immediately after constructing `res`, add:

```js
res.forEach(function(c) { c._searchMatch = searchScope(c, tokens); });
if (tokens.length && !state.here) res.sort(function(a,b) {
  return a._searchMatch.rank - b._searchMatch.rank;
});
```

Keep the existing `matches()` token check so queries spanning multiple fields
and existing service aliases continue working. This patch ranks location
results first without silently discarding valid street/name matches. In the
collapsed-row HTML renderer, append this escaped label to the subtitle:

```js
(tokens.length && c._searchMatch && c._searchMatch.rank > 0
  ? ' · Matched ' + esc(c._searchMatch.fields.join(', ') || 'combined fields')
  : '')
```

Here `tokens` means the current expanded query tokens (define locally with
`expand(state.q).split(" ").filter(Boolean)` if not in renderer scope).
Use the same `searchScope()` for hidden-index rows after decoding them as
`{id:row[0],n:row[1],c:row[2],p:row[4],r:row[5],a:row[6]}`; never treat `row[4]`
as an address. Existing UI-built address sidecars may remain redundant.
Cache normalized per-field text before applying this on each keystroke.
A strict location-only mode can filter rank 0 and offer secondary matches
under a separate “Name/address matches” heading; do not infer administrative
province from a substring in a street or facility name.
