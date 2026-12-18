#!/usr/bin/env python3
"""Build only the four older handouts expanded on December 18, 2026 (Know your CKD stage, PhilHealth benefits,
Pregnancy and CKD, AV fistula self-care), without running every other builder.

    python3 docs/handouts/new/build_thin2_handouts.py [slug ...] [--html]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_new_handouts as B  # noqa: E402
import part1, part3  # noqa: E402

B.BUILDERS = [B._clinical_b.ckd_stage.build] + [B._clinical_b._wrap_one(b) for b in (part3.philhealth, part3.pregnancy, part1.av_access)]

if __name__ == '__main__':
    B.main(sys.argv[1:])
