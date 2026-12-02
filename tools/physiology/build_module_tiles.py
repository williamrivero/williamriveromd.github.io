#!/usr/bin/env python3
"""Optimize dedicated course-card artwork, independently of vignette heroes.

python3 tools/physiology/build_module_tiles.py --src /path/to/generated/art
Input: module-00.png through module-12.png. Does not regenerate course pages.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageOps
import course as C

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--src', type=Path, required=True)
    args = parser.parse_args()
    for n, slug, *_ in C.MODULES:
        source = args.src / f'module-{n:02d}.png'
        # Contain the complete composition: never crop labels or anatomical parts.
        with Image.open(source) as image:
            tile = ImageOps.pad(image.convert('RGB'), (640, 360),
                                method=Image.Resampling.LANCZOS, color='#fffdf9')
        output = ROOT / 'images' / f'{C.file_for(n, slug)[:-5]}-concept-tile.webp'
        tile.save(output, 'WEBP', quality=86, method=6)
        print(f'{output.name}: {output.stat().st_size:,} bytes')


if __name__ == '__main__':
    main()
