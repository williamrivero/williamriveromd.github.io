#!/usr/bin/env bash
# Rebuild guides/dialysis-not-a-free-pass.html and run the per-guide patch pipeline (setup-guide steps).
set -e
cd "$(dirname "$0")/../.."
G=dialysis-not-a-free-pass.html
python3 tools/dialysis_freepass/build_guide.py
python3 -c "import json;d=json.load(open('tools/dialysis_freepass/refs.json'));k=sorted(d,key=lambda x:d[x].lower());json.dump({'$G':[d[i] for i in k]},open('/tmp/freepass-refs-overrides.json','w'),ensure_ascii=False)"
for s in "patch_master_css.py --guide $G" "patch_font_link.py --guide $G" "patch_hero_fetchpriority.py --guide $G" \
  "patch_hero_fullwidth.py --guide $G" "patch_hero_maxwidth.py --guide $G" "patch_image_lightbox.py --guide $G" \
  "patch_symptom_widget.py --guide $G" "patch_share_buttons.py --guide $G" "patch_guide_rail.py --guide $G" \
  "patch_mode_cls.py --guide $G" "patch_mode_restore.py --guide $G" "patch_signature_position.py --guide $G" \
  "patch_last_reviewed.py --guide $G" "patch_published_time.py --guide $G" "patch_reading_time.py --guide $G" \
  "patch_references_accordion.py --overrides /tmp/freepass-refs-overrides.json --guide $G" "patch_hero_meta.py --guide $G" \
  "patch_share_title.py --guide $G" "patch_canonical_clean_urls.py --guide $G"; do
  python3 $s > /dev/null
done
python3 patch_responsive_images.py --guide $G > /dev/null || true
python3 patch_share_slot.py --guide $G > /dev/null || true
python3 patch_vignette_trim.py > /dev/null || true  # site-wide measure; revert unrelated churn before committing
python3 patch_theme_modes.py --page guides/$G > /dev/null
python3 patch_footer_attribution.py --guide $G > /dev/null || true
python3 patch_atlas_links.py > /dev/null
python3 patch_lang_float.py --guide $G > /dev/null
for a in audit_apa_references audit_acronym_expansion audit_evidence_snapshot audit_hero_abstract; do
  python3 $a.py --guide $G | tail -4
done
