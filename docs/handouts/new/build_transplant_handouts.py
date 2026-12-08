#!/usr/bin/env python3
"""Build only the kidney donation and kidney transplant handouts (December 8, 2026).

Same steps as build_new_handouts.py (clinical_b pages, references, figures, PDF, page check, thumbnail), without
re-measuring every other handout.

    python3 docs/handouts/new/build_transplant_handouts.py          # both
    python3 docs/handouts/new/build_transplant_handouts.py --html   # HTML only
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_new_handouts as B  # noqa: E402
import part8  # noqa: E402

B.BUILDERS = [B._clinical_b._wrap_one(b) for b in (part8.donation, part8.transplant)]

if __name__ == '__main__':
    B.main(sys.argv[1:])
