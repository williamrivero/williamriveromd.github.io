# Round 8 UI performance

Source profile and implementation, December 3, 2026. No browser, builder,
sitemap, site patch script, commit, or push was run. Device targets remain
LCP ≤2 s, INP ≤200 ms, pan approximately 60 fps, CLS 0, dialysis approximately
5.7 s at 4× CPU / Slow 4G / 390 px. Browser metrics are not verified here.

- Main script: 52,260 → approximately 47,720 bytes gzip (Python gzip, before
  `HEAD` versus source). Card rendering, phone formatting, contact menus,
  Directions, Share, and listing disclosures now have a lazy factory boundary.
  The phone module adds another 18,193 bytes deferred from boot, approximately
  22.7 KB removed from the initial JavaScript dependency chain in total.
- Card chunk: approximately 6.9 KB gzip, population 1.35 KB, drive time 0.87 KB,
  extra service controls 0.22 KB. The builder fingerprints all five new chunk
  sources plus phone, emits their URLs in config, and includes their freshness
  in `--check`. It was not executed; generated HTML/fingerprinted copies are
  intentionally not refreshed during the concurrent data run.
- Idle prefetch only warms the card/phone HTTP cache after a paint opportunity;
  it does not execute the code. First-card taps share one loader and render a
  loading message, then finish the latest tap. Failure permits retry. Tile Call
  uses published international dial data immediately, or lazily normalizes a
  local number before dialing. Tile Directions loads its chooser on demand.
- Counts classify records once instead of filtering the full dataset per chip.
  Counts no longer replace chip contents on every refresh. Chip presses paint
  before deferred work (animation frame plus timer). Search waits 150 ms.
- Existing fixed 72 px virtualization is retained, with a small buffer and at
  most one extra selected/focused row. Unchanged result IDs preserve rows and
  scroll. Moving maps suppress list rendering; moveend refreshes pending rows.
  Unchanged viewport IDs also skip map-source rebuilding. Redundant focus calls
  are avoided; accessible dialog entry and keyboard restoration remain.
- All facility features use symbol icons registered in MapLibre's internal
  sprite atlas (17 approved types plus multi-service/precision variants).
  There is no separate prepacked atlas file. Only the selected facility uses a
  DOM marker. It pauses on movestart, resumes on moveend, and pauses offscreen,
  in hidden documents, reduced motion, and E-paper. The per-move DOM geometry
  callback is removed. Clusters use radius 68 and maximum zoom 12, leaving
  street-zoom pins separate; clusters remain circles, pins teardrops.
- Header ResizeObserver entries supply geometry; repeated synchronous boot,
  font-ready, and orientation measurements are removed. Integer formatting
  reuses one Intl formatter instead of constructing one per number.
- Locator-generated pages remove Google Fonts links and use system typography
  for body and hero: expected avoidance of the reported 49 + 24 KB font files
  and their CSS dependency. Site navigation gets defer on this page only; its
  fixed 56 px header retains its geometry. Shared files are unchanged.
- A seven-round Node/JSDOM microbenchmark (median of last five, 500 core rows,
  unthrottled; not a device trace) measured row HTML 7.04 → 4.70 ms and chip
  status 8.04 → 5.32 ms. These approximate 33% reductions are directional only.
  The removed per-move callback and unchanged-ID updates do zero list rebuilds
  or geometry reads on those paths; actual frame/INP savings need device traces.

Harness hooks: `locator-result-row`, `locator-tile-call`, and
`locator-tile-directions`. Existing `locator-details-*` hooks remain.

Remaining: browser LCP/INP/CLS/FPS and five journey measurements; builder and
output freshness after the concurrent data work. The shared dim stylesheet
still blocks a saved dim theme; moving it async without critical theme CSS
could change first-paint geometry, so it is unchanged. Basemap PBF glyphs,
sprite PNG, and PMTiles ranges are unchanged. A future shared-theme improvement
would separate small initial theme tokens/geometry from noncritical guide CSS.

## Data adoption follow-up (December 3)

The UI source now boots from `/kidney-care/data/build-counts.json`, whose
complete `services` replace the older embedded counts. No startup FDC request
or idle NHFR counts request remains. The kidney manifest is fetched only when
an active kidney type needs it. With default HD/PD/transplant selection, PD is
the smallest nationwide payload: it supplies the first list and map. After a
paint opportunity, an idle job loads the remaining still-enabled types. Each
arrival refreshes the list, map and selects independently. “Only,” quick-start,
journey and history activation use the same cached, retryable type loaders.
Search/Near me expedite any pending active kidney loads. Optional indexes and
address companions now load only for enabled types; switching on a type during
search requests its index. Disabled types' previously cached matches remain
available, but searching does not fetch disabled types merely to count hidden
matches. Water-lab data loads only when its About fold opens.

Cold local facility data, Python gzip level 9, mtime=0 (excluding HTML, scripts
and external map resources):

| Stage | Before | After |
|---|---:|---:|
| Initial data through first available default view | 196,218 B | 7,972 B |
| All three default types after idle | 196,218 B | 201,587 B |

The first-view total is counts 2,190 + manifest 199 + PD 5,583 bytes. HD adds
185,522 and transplant adds 8,093 at idle. The complete default transfer grows
5,369 bytes because per-type metadata/overlapping records are repeated; IDs
are deduplicated during ingestion, preserving linked PD/transplant services.
Single-type URLs fetch only their selected kidney payload. Opaque direct
center IDs may require all kidney payloads to resolve the record, including
inactive types; NHFR IDs can also require enabled NHFR indexes/regions because
there is no shared ID-to-payload directory.

Kidney payloads currently contain complete records, including card-only fields.
Those details arrive with their type payload; card presentation code still
loads on opening a card. Separate kidney detail shards and regional kidney
payloads require a future data change and were not fabricated in UI code.
No layout/CSS change was made. Browser CLS, console, LCP/INP and device timings
remain unmeasured: browsers are prohibited for this task. The new JSDOM test
checks startup requests, first list/map, idle completion, independent type
activation, scoped search, kidney card content, water-lab activation, and a
direct link to an inactive kidney type, with no captured warnings/errors.

Validation: all 28 `tools/locator/test_*.cjs` passed with
`NODE_PATH=/tmp/locator-perf/node_modules`; the loading test was rerun after
ensuring the About fold loads its lazy phone/card formatter. `git diff --check`
also passed.
No builders/data files, emitted HTML/fingerprinted bundles, cache rules,
sitemap/patch scripts, other worktrees, commits or pushes were changed by this
follow-up. Generated-page adoption remains pending the authorized build stage;
existing Round 8 source chunk changes likewise require that stage.

## Real iPad follow-up: UI source

Items 1–6 of the December 3 addendum are implemented in the locator sources and
page template. Center identity is compact, actions precede program disclosures,
and merged program records supply their own accreditation expiry/confirmation.
Supported full screen targets `#lc-app`; rotation and breakpoint changes refresh
drawers and map size. Portrait tablets keep the list beside the map, with Filters
behind its tab. Narrow search occupies its own row; the journey strip scrolls
with an edge fade. Counts say “not on map,” More filters uses full-width short
choices, and the population key is collapsed by default. In portrait the key
lives in Filters outside the map. No new motion or asynchronous geometry restore
was added; existing theme tokens and reduced-motion rules remain in use.

Stable `data-testid` values: `locator-search-row`, `locator-title-row`,
`locator-count-note`, `locator-pop-legend`, `locator-map`, `locator-filters`,
`locator-index`. Primary selectors: `.lc-facility-header`, `.lc-panel-actions`,
`.lc-license`, `#lc-fullscreen`, `.lc-portrait-tablet`, `#lc-pop-map-legend`.
New tests: `test_round8_ipad.cjs` exercises full-screen entry/exit support,
rotation cycles with panel state, per-program dates, and source layout contracts.
The Round 7 count assertion now expects the required shorter wording.

The separate visual regression harness (item 7), physical device geometry,
performance numbers, and CLS measurement are not part of this source-only run.
No browser, builder, data edit, generated-page/bundle refresh, sitemap/patch
script, commit, or push was performed. Publication requires the later authorized
build stage to adopt the template and fingerprinted sources.

## iPad harness follow-up: portrait width and title wrapping

Portrait tablets now share a `min(340px,40vw)` column between Centers and the
replacing center details panel. Filters hides Centers while open; layout events
still close drawers on rotation. Both layout and drawer handlers listen for
visualViewport resize. Landscape drawer widths remain unchanged.
At 1180 px and below the heading and prompt occupy the first header row;
five complete journey chips occupy a separate horizontal scrolling row without
a fade masking their text. Header height reserves the second row before paint.
Search now says “Search city, province or clinic”; municipality choices say
“Pick a region first” and “All cities / towns.” Full-width select styling uses
compact text and reserves arrow space in all themes.
Source/JSDOM tests cover the width formulas, shared details width, header grid,
nonshrinking chips, exclusive Centers/Filters visibility and visualViewport
rotation. Physical text fit and map geometry await the external WebKit harness.
No browser, builder, data edit, generated bundle refresh, commit or push ran.
Validation: all 28 `tools/locator/test_*.cjs` passed with
`NODE_PATH=/tmp/locator-perf/node_modules`; the targeted iPad test also passed
again after the final header adjustment. `git diff --check` passed.


## iPad harness follow-up: full-width portrait map

Supersedes the portrait column layout described above. At portrait widths up to
1180 px (including every portrait width at or below 900 px), CSS reserves the
entire workspace for the map before hydration. Centers and Filters are exclusive
left overlays, with the existing pull tabs; expanded details replaces Centers
with the same `min(340px,42vw)` border-box width, including padding. No drawer or
details state allocates a grid track. Rotation retains the existing landscape
layout and reapplies drawer state on returning to portrait.

The portrait scrim no longer intercepts map gestures. Navigation and full screen
stay on the uncovered right side, with 44 px controls; selection padding accounts
for either drawer or expanded details. Existing theme tokens supply overlay
colors. The portrait geometry does not depend on deferred classes or animation.

Source/CSSOM tests cover full-width map positioning, shared border-box drawer
bounds, controls, map padding, and exclusive drawer lifecycle through rotation
with details open/closed. Physical WebKit rectangles and CLS require the user's
external harness; no browser or builder is run here. Generated HTML/bundles are
not refreshed by this follow-up.

Validation: all 29 `tools/locator/test_*.cjs` pass with
`NODE_PATH=/tmp/locator-perf/node_modules` (the Round 5 test now excludes portrait
media from its landscape assertions). The Round 5 and iPad tests passed again
after the final 44 px quick-start and wrapping action-grid adjustments.
`git diff --check` passes. No data, builder, generated asset, browser, sitemap,
patch script, commit, push, branch switch, or other worktree changes were made.

## Details-panel screenshot follow-up

The close control is absolutely positioned in the compact sticky header with a
44 px target and reserved text padding; it no longer owns a row. The expanded
portrait panel drops its former 56 px top padding. Actions use four equal tracks
on iPad and two equal tracks on iPhone, with unbroken labels and compact icons.
Phone details use the full available panel width. Multiple phone numbers share
one Call chooser with a chevron and an absolutely positioned menu, including the
primary number; additional email addresses remain in Contact. Opening contact
and confirmation menus does not allocate layout space.

License rows retain each program's dates and confirmation control. The DOH row
says “DOH-licensed (NHFR) · valid <date>”; validity-as-published context lives in
the disclosure. Renewal due appears inline without repeating the expiry date.
Confirmation tags share the row when space permits and wrap below otherwise.
All interactive targets retain a 44 px minimum and existing theme tokens.

Validation: all 28 top-level `tools/locator/test_*.cjs` pass with
`NODE_PATH=/tmp/locator-perf/node_modules`, including updated Call chooser and
license-copy assertions and new CSSOM/DOM regression coverage in the iPad test.
The nested financial-assistance layer test also passes. JavaScript syntax and
`git diff --check` pass. No browser/device geometry or CLS measurement was run.
No builder, generated-file refresh, data edit, sitemap/patch script, commit,
push, branch switch, or other worktree access was performed for this follow-up.

## Journey regression follow-up

All five quick-start handlers request their selected type loaders before
returning; HD is first for dialysis/travel, KT for transplant, and YAKAP/GAMOT
for primary care. Active manifests and first payloads now request high network
priority. Indexes and background companions retain normal priority. Chip taps
also start the shared card/phone loader immediately; first-paint HTTP prefetch
has a 250 ms idle timeout.

The financial city handler previously called the lazy card module even when it
was absent, throwing before it could insert office actions. It now has a compact
header/action renderer that works without either script. First card opening uses
the same synchronous renderer, completes the normal dialog/history lifecycle,
and fills the full presentation when the shared loader resolves. Published Call
links and a usable maps link survive script failure. No phone is invented for
records without a published number; those offer Directions.

Map movement previously suppressed forced list renders as payloads arrived.
Those first rows now render even if moveend has not arrived. Travel has no
index, drive-time, or transport prerequisite. These remove source-level blocking
paths; the reported 38.3-second trace and new device journey times cannot be
verified without the prohibited browser run.

`test_round8_journeys.cjs` exercises each chip with no idle jobs or card/phone
code, checks synchronous loader order, first tile actions, immediate expanded
header/actions, financial city Call, and data arrival during map movement.
Generated pages/bundles remain pending a separately authorized build.

Validation: all 29 top-level `test_*.cjs` and the nested financial-assistance
layer test pass with `NODE_PATH=/tmp/locator-perf/node_modules`. JavaScript
syntax and `git diff --check` pass. No browser, builder, data edit, generated
bundle refresh, sitemap/patch script, commit, push, or branch switch was run.
