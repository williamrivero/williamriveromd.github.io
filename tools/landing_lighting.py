"""Landing pages that carry the ocean lighting (Daylight / Twilight / Night), and their bootstrap markup."""
import hashlib
from pathlib import Path
import re

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LANDINGS = {
    "index.html": "#iceberg-library",
    "academy/index.html": "#rca-landing",
    "guides/normal-kidney-physiology.html": ".pl-hero",
    "atlas/index.html": ".at-hero",
    "academy/emergency-readiness.html": ".er-hero",
    "guides/index.html": ".gl-hero",
    "journal-club/index.html": ".jl-hero",
    "clinical-reasoning/index.html": ".rr-hero",
    "drugs/index.html": ".dl-hero",
    "drugs/rx-check.html": ".dl-hero",
    "guides/calculators.html": ".cl-hero",
    "guides/lab-interpreter-guide.html": ".lil-hero",
    "kidney-care/index.html": ".dm-hero",
    "kidney-kitchen/index.html": ".kk-living",
    "tl/kidney-kitchen/index.html": ".kk-living",
    "renal-arcade.html": ".al-hero",
    "downloads/index.html": ".hl-hero",
    "health-statistics.html": ".hs-hero",
    "about.html": "main>.hero",
    "updates.html": ".ul-hero",
    "review.html": ".rv-hero",
    "verify.html": ".rv-hero",
    "help.html": ".rv-hero",
    "visitor-reviews.html": ".rv-hero",
    "about/whats-new.html": ".ul-hero",
    "watch/index.html": ".wl-hero",
    "paratus/index.html": ".er-hero",
    "paratus/emergency-readiness.html": ".er-hero",
    "guides/ckd-label-scanner.html": ".cnh-hero",
    "guides/calc-ckd-nutrition-rx.html": ".cnh-hero",
    "guides/ckd-recipe-analyzer.html": ".cnh-hero",
    "nutrition-tools.html": ".cnh-hero",
    "drugs/interactions.html": ".dl-hero",
    "drugs/med-scheduler.html": ".msl-hero",
    "guides/nephrology-atlas-illustrations.html": ".at-hero",
    "guides/nephrology-atlas-3d.html": ".at-hero",
    "guides/nephrology-atlas-pathology.html": ".at-hero",
    "guides/nephrology-atlas-radiology.html": ".at-hero",
    "guides/nephrology-atlas-videos.html": ".at-hero",
}

def change(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Check shared Appearance integration: {old}")
    return text.replace(old, new)


def lighting_block(block, rel):
    """The shared bootstrap plus this page's landing lighting. Same runtime, same saved choice as every inner page."""
    kind = {'index.html': 'home', 'about.html': 'about', 'kidney-kitchen/index.html': 'kitchen',
            'tl/kidney-kitchen/index.html': 'kitchen'}.get(rel, 'section')
    version = hashlib.sha1((ASSETS / 'landing-lighting.css').read_bytes()).hexdigest()[:10]
    markup = (f'<script>document.documentElement.dataset.landing="{kind}"</script>\n'
              f'<link rel="stylesheet" href="/assets/landing-lighting.css?v={version}">')
    return change(block, '<!-- rc-theme-boot -->', '<!-- rc-theme-boot -->\n' + markup)


def ensure_widget(html, rel):
    if rel in ('index.html', 'about.html') and 'id="darkToggle"' not in html:
        button = ('<div class="float-controls no-print"><button id="darkToggle" class="float-btn" '
                  'type="button" aria-label="Appearance"><svg aria-hidden="true" viewBox="0 0 24 24" '
                  'fill="none" stroke="currentColor" stroke-width="2"></svg></button></div>')
        html = change(html, '</body>', button + '</body>')
    return html
