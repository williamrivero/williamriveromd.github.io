# Round 9

## P0 — iPad interaction fixes

The close-details path delegated cleanup to `history.back()` and returned with the
expanded dialog and its inert map/panels still active. Cleanup therefore depended
on an asynchronous `popstate` arriving and taking the expected branch. The map
wrapper also contains the drawer tabs, so retained inertness disables both map
input and the controls that could reopen the drawers. Closing now removes the
dialog and releases inertness synchronously before navigating history, preserving
the selected center on the subsequent history event. Drawer close also releases
stale map inertness when no dialog remains. Closed scrims explicitly reject hits.
No transition event is required for cleanup. This identifies a code-level failure
path; physical iPad confirmation remains necessary.

All tool controls use `touch-action: manipulation`; map gestures and accessible
page pinch zoom remain available. Portrait Filters anchors to the right (Centers
stays left), independent of rotation. All numeric type counts use the same view,
search, and filter scope; unloaded types say “Load to count” instead of presenting
national source totals as local counts. The Show grid uses content-sized rows to
avoid stretching the closed More services disclosure. Cards have one short
barangay note and a button-controlled longer explanation; display casing preserves
Filipino particles, BF and Roman numerals. Expanded copies remap disclosure IDs.

Validation: `test_r9_p0.cjs` covers five repeated drawer cycles and a history
traversal that never delivers popstate, plus static built/source contracts. The
visual regression harness includes touch, hit-testing, drawer side, count, gap,
and disclosure checks. JSDOM checks do not establish Safari rendering behavior.

The browser regression run could not start: the requested NODE_PATH has JSDOM
but no `playwright` module. No WebKit/Chromium screenshots or physical-device
results are claimed for this patch.

Final checks: build and `--check` pass; all 31 `test_*.cjs` pass with
`NODE_PATH=/tmp/locator-perf/node_modules`; full Google-data value audit passes
across 8,521 files. JavaScript syntax checks and `git diff --check` pass.
No commit, push, merge, or changes outside this worktree were made.

## S2 — chip and moveend scheduling

Before: the normal chip deferred loading, URL writes and one complete update;
retry performed loading and update directly in onclick. After: onclick only
changes selection/aria-pressed and schedules a coalesced post-frame idle job
(the existing aria-pressed CSS supplies the selected appearance). Retry follows
that same path. URL writes have their own coalesced idle job. Chips remain
mounted; count text changes in place.

Filtering and type-count scans now yield at a 6 ms deadline, with cancellation of stale generations. Virtual rows retain the
existing content-visibility/intrinsic sizing and render in similarly bounded
chunks capped at 20 rows; only the visible window plus focused/selected rows is mounted. List
rendering and the coalesced MapLibre update are separate tasks. Viewport-only
moveend uses cached mapResults, does not rebuild/recluster the source, and skips
list work when IDs are unchanged. Updates interrupted by gestures are retried
after moveend; __lcStats remains available. One idle triggerRepaint after the
first map idle warms rendering without moving the camera.

The finder already has prepaint theme selection, inline critical Dark/Dim rules,
and a media=print/onload swap for theme-dim.css; this remains finder-only.
Tests now drain scheduled work where they previously assumed synchronous DOM
completion. Offline scheduling tests cover bounded yields, stale cancellation,
and the minimal chip handler. No browser timing or physical-device performance
is inferred from these tests: the 35 ms paint, 8 ms slice, INP/LCP/CLS and pan
frame targets still require a new Chromium trace (Playwright is absent from the
specified NODE_PATH).

S2 validation: build, --check, JavaScript syntax and diff whitespace checks pass.
All 31 test_*.cjs pass with NODE_PATH=/tmp/locator-perf/node_modules (the
compact-journey scheduling assertion was corrected and rerun after the suite).
The Google-data value audit passes across 8,521 files. The pre-existing
regression/reg.js working-tree edit was preserved. No commit or push was made.

## P1 — launch blockers

The real-iPad left-opening Filters report exposed an unsafe CSS contract: the
portrait rule assigned both drawers the left anchor/closed transform, then a
later portrait rule corrected Filters with an important inset shorthand.
JavaScript chose drawer mode from inner dimensions while CSS used orientation;
Safari rotation can settle those signals at different times. Emulation did not
establish which Safari timing path occurred on the device. Side now comes only
from the drawer key (Centers l, Filters r), is reapplied on activation/layout,
and clears inline left/right/transform and stale opposite-side classes.
Specific data-side longhand rules own anchors, closed/open transforms and the
inner-edge close button in every active drawer layout. Orientation and visual
viewport resize reapply after two animation frames and again after 300 ms;
pageshow also reapplies.

All type chips now count unique matching cards within current map bounds,
independent of the list's area toggle. Unmapped cards count only for a matching
search or region filter. Moveend schedules the existing idle/chunked count pass;
national hero/About totals remain unchanged. Static fixtures cover scope and
source-record deduplication; reg.js adds mobile/touch iPad first loads, both
rotation cycles, 820/1024 portrait sizes, phone side checks and local counts.
Browser execution was attempted locally: WebKit aborted at launch and Chromium
also could not launch in this restricted environment. The browser checks and
physical-iPad confirmation remain unverified; no emulated pass is claimed.

P1 validation: build and --check pass; all 31 test_*.cjs pass with
NODE_PATH=/tmp/locator-perf/node_modules. JavaScript syntax and diff whitespace
checks pass. The Google-data value audit passes across 8,521 files. Generated
fingerprinted assets and page references are refreshed. No commit, push, or
merge was made.

## P2 — real-iPhone launch blockers

Phone drawers now use min(88vw, 420px), with two-line names, city and badge
above 44px icon actions; search and Near me each fill a row. The virtual list
uses matching 148px phone rows and resets its geometry across the phone
breakpoint. The 641–1180px portrait column remains min(340px, 42vw).
Short landscape (height <=500px only) gets a 48px title/menu line and a map
filling the remaining workspace below the measured site header. The menu
invokes the five existing journey buttons; About remains below the workspace.
Existing drawer identity, close-on-layout behavior and tap scheduling remain.
Unloaded types show light-file totals explicitly suffixed “national”; loaded
types switch to the existing unique-card view scope. Loading/Retry remain.
The shared UTC-safe English long-date formatter covers cards, source and
confirmation labels, assistance/transport snapshots and hospital context;
static templates use the same English month names.

Added date/phone contracts and iPhone WebKit mobile/touch checks in reg.js.
Build and freshness checks, all 33 test_*.cjs (with the requested NODE_PATH),
syntax/whitespace checks and the Google-data audit (8,521 files) pass. Browser regression execution was attempted, but macOS restrictions
abort WebKit and Chromium at launch (Chromium MachPort permission denied).
No geometry, screenshots, physical-device pass or performance measurement is
claimed. The browser checks are emulation and remain unverified here; the
existing duringMove=0 scheduling contracts pass. No commit, push or merge.
