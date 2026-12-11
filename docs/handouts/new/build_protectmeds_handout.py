#!/usr/bin/env python3
"""Build only the dialysis "Medicines That Protect My Kidneys and Heart" handout (December 11, 2026).

Same steps as build_new_handouts.py (clinical_b pages, references, PDF, page check, thumbnail), without re-measuring
every other handout.

    python3 docs/handouts/new/build_protectmeds_handout.py          # build
    python3 docs/handouts/new/build_protectmeds_handout.py --html   # HTML only
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_new_handouts as B  # noqa: E402
import part_protectmeds  # noqa: E402

B.BUILDERS = [B._clinical_b._wrap_one(part_protectmeds.builder)]

if __name__ == '__main__':
    B.main(sys.argv[1:])
