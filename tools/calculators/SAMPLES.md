# Worked calculator samples

`data/calculator-samples.json` is the reviewed scenario source. `build_calc_app.py`
embeds it in the fingerprinted shared UI bundle, so samples also work offline.
Edit the JSON and `assets/calc-ui.js`, then run the builder; never edit a hashed file.

Keys are extensionless repository paths, including the two `/paratus/` copies.
Each value is an array of calculator-unit definitions. A definition with `unit`
matches the unit's stable DOM ID; otherwise its array position matches the outer
calculator cards. Toolkit `section.calc` elements are units too.

Each definition has a short `label` and explicit `values`:

```json
{
  "unit": "my-tool",
  "label": "Sample: a complete synthetic scenario",
  "values": [{"id": "my-age", "value": "64"}],
  "run": ["#my-calculate"]
}
```

Use `id` for stable fields, `selector` for stable repeating-row positions, or
`field` for an indexed field without an ID. Checkbox/radio values are booleans.
Dates accept `today`, `today-365d`, `today+14d`, and date-times such as
`today-1dT20:00`. Offsets use calendar days, including across daylight-saving
changes. Absolute historical dates are also supported.

- `click`: native setup controls, before field assignment.
- `rows`: `{container, add, count, reset}`; adds rows through the page's own
  control. Use `reset` and `preserve` when the example needs an exact row count.
- `preserve`: containers whose original child nodes restore on Clear.
- `actions`: native answer buttons after field assignment.
- `run`: explicit calculation controls. An empty array is intentional for
  live tools and model-backed hooks. Without this key the shared runner finds
  the native calculation button.
- `clear`: optional native reset controls before restoration.

For a tool with private arrays, button answers, unit modes, or cached exports,
attach `root.rcmSample = {capture, fill, restore}` in the page's own closure.
`capture()` saves opaque original state; `fill()` completes the worked scenario;
`restore(state)` runs after generic field restoration and restores the original
model, tab, unit mode, and export/copy state. These hooks must not change formulas
or scoring rules.

All fields are marked `data-rcm-sample` before events. `calc-handoff.js` also
ignores events during a sample transaction, including newly created fields.
Native Example/Fixture buttons use the same amber/clear/isolation lifecycle.
Clear restores prior field values, repeating rows, result presentation, and
page-local hook state. A trusted user edit removes that field's sample marker.

Samples must exercise every applicable result panel with plausible, consistent
values. A local-protocol limit supplied only for teaching must be labeled as a
hypothetical input and listed for Dr. Rivero; it must not become a clinical default.

Verification uses the rerunnable `tests/calculator-sample-audit.py`, with
Playwright at 1280 px and 390 px and service workers blocked. The audit handoff
also requires independent arithmetic checks, source review, and explicit clinical
sign-off items; a finite result alone is not a clinical validation.

Rebuild both shared app consumers after changing calculator chrome:

```sh
python3 build_calc_app.py
python3 tools/academy/build_paratus.py
python3 build_calc_app.py --check
```

The first command also refreshes the Dosis shell and saved-tool manifest. The
second rebuilds Paratus copies and its offline manifest from their source pages.

The app builder also fingerprints `assets/hd-access-lifeline-calcs.js` and repoints
its shared calculator consumers. This prevents a clinical arithmetic update from
being paired with the previous engine in browser or service-worker caches. Edit
the unhashed source and rebuild; never edit the generated hashed copy.
