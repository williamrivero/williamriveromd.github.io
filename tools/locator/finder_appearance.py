"""Finder-scoped preferences using the site's unchanged Appearance engine."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'assets'


def replace_once(text, old, new):
    assert text.count(old) == 1, f'Shared theme integration changed: {old}'
    return text.replace(old, new, 1)


def runtime():
    source = (ASSETS / 'theme.js').read_text()
    source = replace_once(source, "var KEY = 'wgmr-theme-mode';", "var KEY = 'wgmr-finder-theme-mode';")
    source = replace_once(source, "return MODES.indexOf(m) >= 0 ? m : 'auto';", "return MODES.indexOf(m) >= 0 ? m : 'light';")
    source = replace_once(source, 'script[src*="/assets/theme."]', 'script[src*="/assets/finder-theme."]')
    source = source.replace("ls('wgmr-dark',", "ls('wgmr-finder-dark',").replace("ls('wgmr-dk',", "ls('wgmr-finder-dk',")
    return source.encode()


def scoped_block(block, dry=False):
    content = runtime()
    name = 'finder-theme.' + hashlib.sha1(content).hexdigest()[:10] + '.js'
    if not dry:
        target = ASSETS / name
        if not target.exists() or target.read_bytes() != content:
            target.write_bytes(content)
    block = block.replace('wgmr-theme-mode', 'wgmr-finder-theme-mode').replace('wgmr-dark', 'wgmr-finder-dark')
    legacy_default = "m=s.getItem('wgmr-finder-dark')==='1'?'dark':'auto';"
    if legacy_default in block:
        block = replace_once(block, legacy_default, "m='light';")
    else:
        assert "m='light';" in block, "Expected the Finder Light default"
    import re
    block, count = re.subn(r'(<script src=")/assets/(?:finder-)?theme\.(?:[a-f0-9]{10}|HASH)\.js(" defer></script>)', r'\1/assets/' + name + r'\2', block)
    assert count == 1, 'Expected the shared Appearance runtime in Finder bootstrap'
    return block
