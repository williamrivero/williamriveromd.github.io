"""Branded 1200 x 630 Academy track share card for a page (Dec 12 2026).

build_academy_og.py writes images/og/academy/<track>.<sha1-10>.jpg. Course generators call track_card() so a track
home, its pre-test, trainer page and final exam (and any module without its own picture) keep pointing at that card
when the pages are regenerated, instead of falling back to a square vignette or the generic dialysis picture.
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://renalcarematters.com"
HUBLIKE = re.compile(r"-(pretest|final-exam|trainer)$")


def card_url(hub):
    """URL of the fingerprinted card for a track hub slug, or None."""
    hits = sorted(p for p in (ROOT / "images/og/academy").glob(f"{hub}.*.jpg")
                  if re.fullmatch(rf"{re.escape(hub)}\.[0-9a-f]{{10}}\.jpg", p.name))
    if len(hits) > 1:       # older fingerprints are kept for a while (tools/asset_retention.py): take the current card's
        stable = ROOT / "images/og/academy" / f"{hub}.jpg"
        fp = hashlib.sha1(stable.read_bytes()).hexdigest()[:10] if stable.exists() else ""
        hits = [p for p in hits if p.name == f"{hub}.{fp}.jpg"]
    return f"{SITE}/images/og/academy/{hits[-1].name}" if len(hits) == 1 else None


def track_card(slug, hub):
    """Card URL when this page should use the track card first (the hub and its pretest/trainer/final exam)."""
    if slug == hub or (slug.startswith(hub) and HUBLIKE.search(slug)):
        return card_url(hub)
    return None
