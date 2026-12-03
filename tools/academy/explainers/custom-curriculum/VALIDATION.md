# Validation — December 3, 2026

- Curriculum Node checks: 30 supported tracks, 548 modules; completion gates, certificate API SQL binding and persistence, full-track regression, completion-date validation, and search compatibility all pass.
- New browser regression checks in capture.py pass: failed quiz retained, passed quiz with insufficient reading retained, correct completed-module count, missing final test, no undefined final values, American date, full labeled sample ID, real Progress Record image download and print action without registration, real final assessment, completed packet with two sample QR labels.
- Browser checks at 1280 and 390 px: builder/learner have no horizontal overflow; house Appearance text size, thumbnail, transcript, lightbox playback and close pass. Watch page and Videos listing pass.
- Schola manifest includes custom learner page, dynamic tools and banks; no MP4 is cached. New watch URL is in sitemap.
- Full final MP4 decodes with no errors. 1280×720 H.264, 30 fps, AAC mono, English selectable subtitles plus burned-in captions. 5,087 video frames, 169.567 seconds. Voice timeline and sample count align within one frame. Audio peak -1.9 dB; mean -18.1 dB.
- Inspected representative full-size frames and timestamped samples across the entire video. Corrected a clipped date capture, module-title overlap, document zoom distortion, and small backup/Progress Record controls. Three review frames are extracted from the final encoded MP4.
- git diff --check, build_theme_dim.py --check, and patch_site_nav.py --check pass. Existing course HTML differs only in generated script placement/fingerprints and Dim-group order. Hero, Assigned-by UI, navigation source, and What's New are preserved.

Menu decision: preserve the approved Learn → Academy → Custom Curriculum Builder narration. The live public site-nav.js is byte-identical to this worktree and includes this path; the local real menu was exercised and recorded. The live Academy page itself returned a 403 browser challenge, so a live click-through could not be completed. No menu changes were needed.

The record renderer already supported a QR when a completed packet was registered. The demo now exercises that branch with a local /api/certs stub and labels both QRs SAMPLE-NOT-VALID. The reason an earlier sample omitted its QR cannot be established from the blocker reports alone. Incomplete records have no verification QR. Record dates already used the American date helper; the certificate now also records the assigned completion date. Curriculum IDs are no longer truncated on records.

Demo-only values: Maria Clara Santos; Dr. Ana Reyes; Sample Dialysis Center; December 20, 2026; SAMPLE-CURRICULUM. Browser-local module results and the registered response are synthetic. All certificate network requests were intercepted locally; none reached production. The assignment link and QR use the canonical renalcarematters.com address and are visibly sample-labeled. The verification screen is explicitly illustrative. No claim of offline video playback is made.

Publication is pending Dr. Rivero's approval. Nothing was pushed or merged.

## Approved revisions — December 3, 2026

Applied Dr. Rivero's three requested fixes: canonical origin in both the displayed
assignment link and encoded QR; one sample label beneath the certificate QR;
and a recording-only widened title field showing the full curriculum title.
The canonical-origin capture serves files directly from the worktree and intercepts
certificate requests. No production request is made for synthetic registration.

Re-rendered only scenes 5, 8, 14, and 15 (indices 4, 7, 13, 14). Reused the other
twelve compressed scene streams from the approved MP4. Decoded pixel hashes prove
all frames in those twelve scenes are unchanged. Final duration remains 169.567 s,
with 5,087 video frames. Narration, captions, timeline, and poster are unchanged.

Re-ran curriculum tests (30 tracks/548 modules), browser capture regression checks,
desktop/phone embedded playback and transcript checks, and Schola inclusion checks.
QR decoding from the final encoded share frame exactly matches the canonical URL.
Accurate OCR of every PNG screenshot asset finds no loopback address and confirms
one certificate sample label plus the complete title field. The encoded-frame
scanner also detects the old share frame's loopback URL as a positive control.
Full-frame address scan result and final commit are recorded in the review REPORT.md.

Final revision audit: all 5,087 encoded frames scanned; zero loopback-address hits. Positive control detects the old loopback URL. Decoded final-frame QR matches the canonical displayed URL.
