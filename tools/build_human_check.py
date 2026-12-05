"""Fingerprint the shared human check and refresh its existing form tags in place."""
import hashlib
import re
from pathlib import Path
from asset_retention import prune_asset
ROOT = Path(__file__).resolve().parents[1]

def main():
    data = (ROOT / 'assets/human-check.js').read_bytes()
    name = 'human-check.' + hashlib.sha256(data).hexdigest()[:10] + '.js'
    (ROOT / 'assets' / name).write_bytes(data)
    for file in ('review.html', 'about.html'):
        p = ROOT / file
        old = p.read_text()
        text = re.sub(r'__HUMAN__|human-check\.[0-9a-f]{10}\.js', name, old)
        if text != old:
            p.write_text(text)
    for p in (ROOT / 'assets').glob('human-check.*.js'):
        if p.name != name and re.fullmatch(r'human-check\.[0-9a-f]{10}\.js', p.name):
            prune_asset(p)
    print(name)

if __name__ == '__main__':
    main()
