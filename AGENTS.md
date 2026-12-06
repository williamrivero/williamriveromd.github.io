# Renal Care Matters production identity

Dr. Rivero's standing instruction (December 5, 2026): use the approved new
Care Loop logo for all current and future Renal Care Matters productions.
This includes website pages, guides, figures, visual abstracts, share cards,
handouts, PDFs, slides, videos, and app assets, including existing materials
being edited or regenerated. Use the exact canonical artwork in
`brand/care-loop-v2/` (including the smooth silhouette refinement approved
December 6, 2026); see `brand/README.md` for variants, clear space, and the
approved narrow ivory medallion treatment for share cards.
Do not redraw, generate an approximation, or reintroduce a retired logo.
Embed the appropriate canonical logo in exported artwork so the identity is
present in the delivered file, not only in the surrounding website header.
Preserve clinical content and the approved design of each production.

# Journal Club visual abstracts

Dr. Rivero's standing instruction (December 5, clarified December 6, 2026): every Journal Club
appraisal includes both an RCM Evidence Posters v1 visual abstract and the
approved FLOW v2 physiology-first flowchart as part of its production workflow.
Follow `docs/journal-club/VISUAL-WORKFLOW.md`. The physiology figure belongs
inside `#physiology`, immediately after its first paragraph. Use the shared
renderer, page-sourced node ledger, short labels and evidence encodings; retain
desktop/phone companions, detailed captions, abbreviations and lightbox/download
support. Both visuals and their checks are required before declaring a new
appraisal production-complete. Label branch previews explicitly; confirm the
production deployment and public page before reporting that an article is live.
This applies to existing and future appraisals. Each physiology visual must
identify where the study's intervention or exposure acts in the pathway, link
that position to the study's measurements and outcomes, and distinguish
established physiology, proposed mechanisms, surrogates and demonstrated
findings. An article without a Physiology first section may be exempt from the
physiology visual requirement; do not invent a mechanism to fill a diagram.
Run `tools/journal_club/check_physiology_coverage.py` across the full collection.

When creating, editing or exporting a Journal Club visual abstract, use the
approved **RCM Evidence Posters v1** identity. Read
`tools/journal_club/visual_abstracts/STYLE.md` and its README, and inspect
`approved-pisces-preview.png` in that directory before changing the design.
Extend `render_editorial_abstracts.py` / `editorial.json`; do not revert to the
historical three-column, calm or Landmark templates. Preserve scientific limits,
appraisal verdicts and source facts. Export desktop and phone companions, run
the documented checks, and refresh hash-versioned URLs with the wiring script.

The repository's `CLAUDE.md` records the broader site conventions and direct-to-
main publication workflow. Apply relevant site rules when working here.

# Read-aloud voices

Dr. Rivero’s standing instruction (December 5, 2026): sitewide read-aloud uses
only the Lessac and Ryan synthetic Piper voices. Never offer or use browser or
device voices, including hidden fallback speech. Cancelled downloads, unsupported
browsers and synthesis failures must pause playback and preserve the place.
