"""Academy "Listen to this module" player (Dr. Rivero, Nov 26 2026). Idempotent.

Reads modules aloud with the device's own voice (Web Speech API), for learners with low vision and learners who are
driving. Free: no server, no audio files, works offline in Schola.

  assets/vendor/easy-speech.iife.js   easy-speech 2.4.0 (MIT, Jan Küster), cross-browser speechSynthesis wrapper,
                                      vendored unmodified (license: assets/vendor/easy-speech.LICENSE.txt)
  assets/academy-listen.js            the player (edit this)
  assets/academy-piper-worker.js      optional "Natural voice": Piper TTS (MIT) on the device, in a Web Worker; the
                                      voice model downloads once from Hugging Face, ONNX Runtime Web and the espeak-ng
                                      phonemizer from jsDelivr (exact npm copies), so the site itself gains one file
  assets/tts-lexicon.js               medical pronunciation dictionary (Dec 4 2026): data/pronunciation-lexicon.json is
                                      written into it by tools/tts/lexicon.py, so the dictionary is inside the hashed
                                      bundle (cached immutable, saved offline with the player)

This patcher:
  1. concatenates easy-speech, the pronunciation dictionary and the player into a fingerprinted assets/academy-listen.<hash>.js (older copies pruned; _headers caches
     /assets/academy-listen.* immutable), so pages never link the unhashed source;
  2. puts <script src="../assets/academy-listen.<hash>.js" defer></script> before </body> on module pages (file names
     with -NN-), or only on the pages in PILOT when it is a set.

Run after every publish (publish_academy.py does, before build_schola.py, so the script joins the offline list).

    python3 tools/academy/apply_listen.py             # apply
    python3 tools/academy/apply_listen.py --dry-run   # report only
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
NAME = "academy-listen"
SOURCES = [ASSETS / "vendor" / "easy-speech.iife.js", ASSETS / "tts-lexicon.js", ASSETS / "academy-listen.js"]


def source_bytes(p):
    if p.name == "tts-lexicon.js":                 # the dictionary data goes in here (tools/tts/lexicon.py)
        sys.path.insert(0, str(ROOT))
        from tools.tts.lexicon import bundle_source
        return bundle_source()
    return p.read_bytes()

# Pilot first (Dr. Rivero previews before rollout). Set to None to cover every module page.
PILOT = None   # rolled out to every module (Dr. Rivero, Nov 26 2026)

TAG_RE = re.compile(r'\n?<script src="[^"]*assets/' + NAME + r'\.[0-9a-f]{10}\.js" defer></script>')
MODULE_RE = re.compile(r"-\d\d-")


WORKER = "academy-piper-worker"


def fingerprint_worker(dry):
    data = (ASSETS / (WORKER + ".js")).read_bytes()
    out = f"{WORKER}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if not dry:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(WORKER + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(WORKER) + r"\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return out


def bundle(dry):
    worker = fingerprint_worker(dry)
    data = b"\n;\n".join(source_bytes(p) for p in SOURCES).replace(b"__PIPER_WORKER__", ("/assets/" + worker).encode())
    out = f"{NAME}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if not dry:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(NAME + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(NAME) + r"\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return out


# Content guides (Dr. Rivero, Nov 29 2026): English-only read-aloud and the figure slideshow on guides. Pilot first;
# set to None to cover every template guide.
GUIDES = ROOT / "guides"
GUIDE_PILOT = None   # rolled out to every template guide (Dr. Rivero, Nov 29 2026, after the lupus-nephritis pilot)
GUIDE_OK = lambda text: '<main class="container">' in text and 'class="nav-pills"' in text


def guide_eligible(name):
    sys.path.insert(0, str(ROOT))
    from patch_symptom_widget import eligible  # noqa: E402
    return eligible(name)


def guide_wanted(f, text):
    if GUIDE_PILOT is not None:
        return f.name in GUIDE_PILOT
    return guide_eligible(f.name) and GUIDE_OK(text)


def tag_guides(tag, dry):
    changed = 0
    for f in sorted(GUIDES.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old:
            continue
        want = guide_wanted(f, old)
        if want and tag in old and len(TAG_RE.findall(old)) == 1:
            continue                                   # already current: leave the tag where it is
        text = TAG_RE.sub("", old)
        if want:
            i = text.rfind("</body>")
            text = text[:i] + tag + "\n" + text[i:]
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    return changed


def wanted(name):
    return name in PILOT if PILOT is not None else bool(MODULE_RE.search(name))


def main():
    dry = "--dry-run" in sys.argv
    hashed = bundle(dry)
    tag = f'<script src="../assets/{hashed}" defer></script>'
    changed = 0
    for f in sorted(ACADEMY.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old:
            continue
        if wanted(f.name) and tag in old and len(TAG_RE.findall(old)) == 1:
            continue  # Keep a current tag in place when another shared patcher runs later.
        text = TAG_RE.sub("", old)
        if wanted(f.name):
            i = text.rfind("</body>")
            text = text[:i] + tag + "\n" + text[i:]
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    g = tag_guides(tag, dry)
    print(f"academy listen ({hashed}): {changed} page(s) updated, {g} guide(s)" + (" [dry run]" if dry else ""))


if __name__ == "__main__":
    main()
