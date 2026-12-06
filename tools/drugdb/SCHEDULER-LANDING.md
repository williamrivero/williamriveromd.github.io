# Med Scheduler landing composition

`generate_drug_pages.scheduler_page()` calls `scheduler_landing.compose()`.
The semantic hero and role scenarios live in `med-scheduler-landing.html`;
styles and presentation-only rotation live in `assets/med-scheduler-landing.*`.
The script never reads or mutates prescriptions or patient profiles. The preview
is a workflow illustration, not a generated prescription. No counts are claimed.

Use the ordinary drug-page generator and theme/identity pipeline to regenerate.
The worker includes the content-versioned landing assets and shared hero effects.
Keep the clinical last-reviewed date for presentation-only changes (`--keep-dates`).
The canonical URL and existing sitemap entry remain `/drugs/med-scheduler`.

With a static server on port 8915 (or `BASE_URL`) and Playwright available:

- `node tools/drugdb/test_scheduler_landing.cjs`
- `node tools/test_hero_effects.cjs`
- `node tools/brand/test_worker_refresh.cjs`
- `node tools/drugdb/build_scheduler_landing_og.cjs` rebuilds the branded 1200 × 630 JPEG.

The shared hero config uses `.msl-hero` / `.msl-visual`, giving the information
panel a particle halo rather than dissolving its text. Shared renderer version 5-scheduler
adds the scheduler selector; existing landing loaders are cache-versioned together.
