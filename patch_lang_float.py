#!/usr/bin/env python3
"""Floating language switch (ENG · TAG · CEB · KAP) on every page with translations (Nov 30 2026, Dr. Rivero).

A page qualifies when it has the four header language chips (#glb-en … #glb-kap). The widget sits above the
Auto/Light/Dim/Dark/E-paper button in the bottom-right .float-controls stack and drives the page's own chips,
which a <style id="lang-hdr-hide"> in the head hides from the top navbar (the float is the only visible switch).

The script is fingerprinted like guide-rail.js: edit assets/lang-float.js, then run this patcher. It writes
assets/lang-float.<sha1[:10]>.js, prunes older copies and puts one deferred tag before the last </body>:
    <script src="../assets/lang-float.<hash>.js" defer></script>
Idempotent. --check exits 1 if any page needs a change; --dry-run lists them; --guide <file> limits to one page.
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[0]))
from tools.asset_retention import prune_asset
import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
TAG_RE = re.compile(r'\s*<script src="(?:\.\./|/)assets/lang-float(?:\.[0-9a-f]{10})?\.js"[^>]*></script>')
# The floating switch replaces the header chips (Nov 30 2026, Dr. Rivero: "We already have a circular widget for
# language. Remove all lang toggles in the top navbar."). The chips stay in the DOM, hidden, because the float clicks
# them and mirrors their active class; the style sits in <head> so they are hidden before first paint (no shift).
# The second selector covers the older guides whose chips sit in the bar under the header (.guide-toggle-bar beside
# the audience toggle, or .guide-lang-bar): it hides only the wrapper that holds the chips, never the audience toggle.
HIDE_RE = re.compile(r'\s*<style id="lang-hdr-hide">.*?</style>', re.S)
HIDE = ('<style id="lang-hdr-hide">.site-header .header-lang,div:has(> #glb-en)'
        '{display:none!important}</style>')


def fingerprint(write: bool) -> str:
    raw = (ASSETS / "lang-float.js").read_bytes()
    name = f"lang-float.{hashlib.sha1(raw).hexdigest()[:10]}.js"
    if write:
        out = ASSETS / name
        if not out.exists() or out.read_bytes() != raw:
            out.write_bytes(raw)
        for old in ASSETS.glob("lang-float.*.js"):
            if old.name != name:
                prune_asset(old)
    return name


def eligible(text: str) -> bool:
    return all(f'id="glb-{c}"' in text for c in ("en", "tl", "ceb", "kap"))


# Academy modules with the English | Taglish switch (tools/academy/apply_taglish.py, RCM-TL-SWITCH markers) get the
# float too (Dec 12 2026, Dr. Rivero), but their in-page switch stays visible: no lang-hdr-hide style there.
def pair(text: str) -> bool:
    # Kidney Kitchen (Dec 23 2026): the English | Tagalog pills of tools/kitchen/lang_switch.py (KK-LANG) are links between
    # two pages; the float clicks them the same way.
    return ("<!-- RCM-TL-SWITCH -->" in text or "<!-- KK-LANG -->" in text) and 'id="glb-en"' in text and 'id="glb-tl"' in text


def patch(text: str, tag: str) -> str:
    # Already current (one tag, one hide style, both exact): leave them where they are. Re-inserting them at the end of
    # <head>/<body> on every run made this script and patch_vignette_trim.py (which also appends to <head>) rewrite
    # ~200 guides back and forth within each run (Dec 5 2026 drift fix).
    tags = [m.group(0).strip() for m in TAG_RE.finditer(text)]
    hides = [m.group(0).strip() for m in HIDE_RE.finditer(text)]
    if (eligible(text) and tags == [tag] and hides == [HIDE] and text.find(HIDE) < text.find("</head>")):
        return text
    if pair(text) and not eligible(text) and tags == [tag] and not hides:
        return text
    stripped = HIDE_RE.sub("", TAG_RE.sub("", text))
    if not (eligible(stripped) or pair(stripped)):
        return stripped
    i = stripped.rfind("</body>")
    if i < 0:
        return stripped
    out = stripped[:i] + tag + "\n" + stripped[i:]
    if not eligible(stripped):
        return out
    h = out.find("</head>")
    return out[:h] + HIDE + "\n" + out[h:] if h >= 0 else out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--guide")
    a = ap.parse_args()
    write = not (a.check or a.dry_run)
    name = fingerprint(write)
    tag = f'<script src="../assets/{name}" defer></script>'
    pages = ([ROOT / "guides" / a.guide] if a.guide
             else sorted((ROOT / "guides").glob("*.html")) + sorted((ROOT / "academy").glob("*.html"))
             + sorted((ROOT / "kidney-kitchen").glob("*.html")) + sorted((ROOT / "tl" / "kidney-kitchen").glob("*.html")))
    changed = []
    for p in pages:
        t = p.read_text(encoding="utf-8")
        if "lang-float" not in t and not (eligible(t) or pair(t)):
            continue
        n = patch(t, tag.replace("../assets/", "/assets/") if "kidney-kitchen" in p.parts else tag)
        if n != t:
            changed.append(p.name)
            if write:
                p.write_text(n, encoding="utf-8")
    if a.check and (changed or not (ASSETS / name).exists()):
        print(f"lang-float: {len(changed)} page(s) need patching"); sys.exit(1)
    print(f"lang-float ({name}): {len(changed)} page(s) {'would change' if not write else 'patched'}")
    if a.dry_run:
        for c in changed:
            print("  ", c)


if __name__ == "__main__":
    main()
