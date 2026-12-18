#!/usr/bin/env python3
"""Build only the My Kidney Wallet Cards kit (December 17, 2026).

    python3 docs/handouts/new/build_walletcards_handout.py          # build
    python3 docs/handouts/new/build_walletcards_handout.py --html   # HTML only
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_new_handouts as B  # noqa: E402
import part_walletcards  # noqa: E402

B.BUILDERS = [part_walletcards.builder]

if __name__ == '__main__':
    B.main(sys.argv[1:])
