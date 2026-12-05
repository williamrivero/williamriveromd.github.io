"""Academy page scripts: Highlights & Notes (+ Bookmarks, Resume) and Schola, the Academy app (Dr. Rivero,
Nov 25 2026). Idempotent.

  assets/academy-notes.js   highlights, notes, bookmarks, resume where you left off (localStorage only)
  assets/schola.js          the Schola app: worker registration, install / download panel, track cards, app bar

This patcher:
  1. writes fingerprinted copies assets/<name>.<hash>.js (and prunes older copies); _headers caches them
     immutable, so pages must never link the unhashed files;
  2. puts <script src="../assets/<name>.<hash>.js" defer> before </body> on every academy page (or only the pages
     in PILOT when it is a set), notes first, then Schola;
  3. puts the Schola head block (app manifest, Home Screen icon and title) in every academy page's <head>, replacing
     the site-wide /site.webmanifest and apple-touch-icon links, so "Add to Home Screen" installs Schola.

Runs after every publish (publish_academy.py), so generator rebuilds keep it. Then run
tools/academy/build_schola.py (publish_academy.py does) so the offline file list matches the pages.

    python3 tools/academy/apply_notes.py             # apply
    python3 tools/academy/apply_notes.py --dry-run   # report only
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACADEMY = ROOT / "academy"
ASSETS = ROOT / "assets"
SCRIPTS = ["academy-notes", "schola"]          # load order

# Rollout: every academy page (piloted on POD Module 1 first). Set PILOT to a set of file names to limit it.
PILOT = None

HEAD = """<!-- SCHOLA-HEAD -->
<link rel="manifest" href="/academy/schola.webmanifest">
<link rel="apple-touch-icon" sizes="180x180" href="/brand/care-loop-v2/apps/schola-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Schola">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<!-- /SCHOLA-HEAD -->"""
HEAD_RE = re.compile(r"\n?<!-- SCHOLA-HEAD -->.*?<!-- /SCHOLA-HEAD -->", re.S)
OLD_HEAD_RE = re.compile(r'\n?<link rel="(?:manifest" href="/site\.webmanifest|apple-touch-icon"[^>]*href="/apple-touch-icon\.png)"[^>]*>')


def tag_re(name):
    return re.compile(r'\n?<script src="[^"]*assets/' + re.escape(name) + r'(?:\.[0-9a-f]{10})?\.js" defer></script>')


def fingerprint(name, dry):
    data = (ASSETS / (name + ".js")).read_bytes()
    out = f"{name}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if not dry:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(name + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(name) + r"\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return out


# Content guides (Dr. Rivero, Nov 29 2026): the notes script in its guide mode (bookmarks + "pick up where you left
# off", no highlighting). Pilot first; set to None to cover every template guide. Schola stays Academy-only.
GUIDES = ROOT / "guides"
GUIDE_PILOT = None   # rolled out to every template guide (Dr. Rivero, Nov 29 2026, after the lupus-nephritis pilot)
GUIDE_OK = lambda text: '<main class="container">' in text and 'class="nav-pills"' in text


def guide_wanted(f, text):
    if GUIDE_PILOT is not None:
        return f.name in GUIDE_PILOT
    sys.path.insert(0, str(ROOT))
    from patch_symptom_widget import eligible  # noqa: E402
    return eligible(f.name) and GUIDE_OK(text)


def tag_guides(hashed_notes, dry):
    tag = f'<script src="../assets/{hashed_notes}" defer></script>'
    rx = tag_re("academy-notes")
    changed = 0
    for f in sorted(GUIDES.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old:
            continue
        want = guide_wanted(f, old)
        if want and tag in old and len(rx.findall(old)) == 1:
            continue
        text = rx.sub("", old)
        if want:
            i = text.rfind("</body>")
            text = text[:i] + tag + "\n" + text[i:]
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    return changed


def main():
    dry = "--dry-run" in sys.argv
    hashed = [fingerprint(n, dry) for n in SCRIPTS]
    changed = 0
    for f in sorted(ACADEMY.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old or "</head>" not in old:
            continue
        text = old
        if PILOT is None or f.name in PILOT:
            text = OLD_HEAD_RE.sub("", text)
            if HEAD_RE.search(text):
                text = HEAD_RE.sub(lambda _: "\n" + HEAD, text, count=1)
            else:
                text = text.replace("</head>", HEAD + "\n</head>", 1)
            # Refresh current tags in place: other shared patchers must not reorder the head or scripts.
            for name, asset in zip(SCRIPTS, hashed):
                tag = f'<script src="../assets/{asset}" defer></script>'
                if tag_re(name).search(text):
                    text = tag_re(name).sub(lambda _: "\n" + tag, text, count=1)
                else:
                    text = text.replace("</body>", tag + "\n</body>", 1)
        else:
            text = HEAD_RE.sub("", text)
            for name in SCRIPTS:
                text = tag_re(name).sub("", text)
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    g = tag_guides(hashed[0], dry)
    print(f"academy scripts ({', '.join(hashed)}): {changed} page(s) updated, {g} guide(s)" + (" [dry run]" if dry else ""))


if __name__ == "__main__":
    main()
