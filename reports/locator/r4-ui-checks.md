# Round 4 UI validation

- Branch: `feature/dialysis-locator`. No commit, push, deployment, or shared Atlas/navigation edits.
- Overlay details on tablet/desktop; phone full-screen dialog. Index rows keep fixed geometry and two actions. Panel has Call, Directions, Share, source dates, correction, exact-address request, and Before you go.
- Presentation history retains filter choices, query, scroll, opener focus, and `?c=` on Back; regression includes repeated open/Back on phone and desktop.
- B1: location-scoped geographic searches exclude address-only Cebu matches; city/province then region ranks apply to every type. Tests cover HD, YAKAP, GAMOT, assistance and missing geography.
- B3: uppercase names and place fields use display case; acronym rules retained, badges wrap, city ellipsis removed.
- B4: unconditional map-container resize observer plus transition-end resize/recenter. Previously resizing depended on a selected center.
- B5: owned vector source maxzoom 14; center/cluster/bounds selection capped at 16. See `r4-b5-cause.md` for evidence and uncertainty.
- Population legend remains “People per listed HD clinic” across type choices. Closed drawers are inert; panel focus ring and return focus are covered by DOM checks.
- `NODE_PATH=/private/tmp/locator-validation/node_modules node scripts-qa/locator-r4.cjs`: PASS.
- Existing locator suite: 13/14 PASS after refreshing stale optional manifest references in `kidney-care/index.html`. The remaining `test_center_details.cjs` asserts the superseded “← Back” label and absence of a desktop dialog; it needs a Round 4 expectation update. It was left unchanged because this task excludes edits under tools/locator.
- Compact journey initially failed because the page's old fingerprinted manifest referenced deleted shard `yakap-compact-NCR.ce4ec439c0.json`. Page config now points to the current unversioned first/index manifests for YAKAP/GAMOT; no data/build files were edited by this UI run. The compact journey then passed.
- Source JS syntax checks and `git diff --check`: PASS.
- Chromium launch blocked by sandbox Mach bootstrap permissions; installed WebKit aborts at launch. No browser or real-iPad validation, screenshots, clean-console claim, 4x paint timings, or CLS measurement is available. Browser cleanup used try/finally; no guard.js was found in the searched workspace/runtime locations.
- No new preview URL. Existing preview does not contain these uncommitted changes.
- Requested Downloads report/screenshot directories are outside the writable sandbox roots; reports are in this workspace instead.
- Stable selectors: `[data-testid="locator-details-panel"]`, `locator-details-close`, `locator-details-call`, `locator-details-directions`, `locator-details-share` (the latter four also use data-testid).
