#!/usr/bin/env bash
# Rebuild guides/calc-loop-diuretic-response.html and run the calculator patch steps.
set -e
cd "$(dirname "$0")/../.."
G=calc-loop-diuretic-response.html
python3 tools/loopdiuretics/build_calc.py
for s in "patch_master_css.py --guide $G" "patch_published_time.py --guide $G" "patch_last_reviewed.py --guide $G" \
  "patch_reading_time.py --guide $G" "patch_references_accordion.py --overrides tools/loopdiuretics/refs_calc.json --guide $G" \
  "patch_hero_meta.py --guide $G" "patch_share_title.py --guide $G" "add_calc_nav_pill.py --guide $G" \
  "patch_calc_handoff.py --guide $G" "patch_calc_english_only.py --guide $G" "patch_share_slot.py --guide $G" \
  "patch_guide_rail.py --guide $G" "patch_share_buttons.py --guide $G"; do python3 $s > /dev/null; done
python3 build_calc_app.py > /dev/null
python3 patch_theme_modes.py --page guides/$G > /dev/null
