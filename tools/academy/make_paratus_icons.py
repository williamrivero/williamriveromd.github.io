"""Restore the approved Care Loop family icons; no redraw or font dependency."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.brand.identity import install_icons

if __name__ == '__main__':
    install_icons('paratus')
    print('paratus Care Loop family icons restored.')
