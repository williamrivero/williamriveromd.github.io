# Physiology-first figures — v2 approval gate

The previous stacked-row design was rejected on December 5, 2026. The approved
reference is `/Volumes/Lexar/GitHub/_codex-prompts/physio-figs-approved-mockup.svg`.
V2 reproduces its 680 × 470 desktop geometry: intervention, branch, converge,
then split. FLOW is the only migrated configuration. Do not render the other
26 until Dr. Rivero approves FLOW v2. Explicit --slugs and layout_version=2
are required; old configurations fail validation before writing assets.

```sh
npm ci --prefix tools/journal_club
python3 tools/journal_club/render_physiology_figures.py --slugs flow-semaglutide-kidney-incretins
python3 tools/journal_club/render_physiology_figures.py --slugs flow-semaglutide-kidney-incretins --check
```

Every node has at most four title words and five subtitle words. No body prose,
row headings, tier labels or takeaway sentence is drawn inside the figure. Detail
is retained in fig-desc and the source ledger. Gray dashed kidney actions remain
proposed; neutral REMODEL coprimary findings cannot establish mediation.
The amber surrogate uses only the signed page’s slower eGFR result; its text
omits the mockup’s albuminuria claim, which the signed page does not report.

All SVGs embed Inter Regular and SemiBold from bundled OFL fonts. Rasters load
those exact files. Desktop geometry, fill, border, spacing and arrow routes follow
the approved mockup. Phone 390 × 610 staggers the two branches vertically with
separate rails, then converges and splits. Shared variants support one or two
branches and one to three outcomes; content remains source-validated.

FLOW preview is `/previews/jc-physiology-flow.html`, noindex and not wired into
the live appraisal. SVG/JPEG downloads, hash-versioned sources, lightbox, caption
and abbreviations are retained. Render only FLOW; no main merge, publication or
rollout is part of this approval checkpoint.
