"""Bundle the Listen pronunciation dictionary into the player script (Dec 4 2026).

The player source assets/tts-lexicon.js carries the placeholder "__RCM_TTS_LEXICON__"; the Listen builds
(tools/academy/apply_listen.py for Academy modules and guides, tools/journal_club/apply_study_tools.py for Journal Club)
call bundle_source() so the compact dictionary is written into the fingerprinted player script. A change to the
dictionary therefore changes the script's hash (new immutable file, old pages never see stale data) and the dictionary is
saved offline wherever the player is (Schola saves the player script with every module).

Source of truth: data/pronunciation-lexicon.json (built by tools/tts/build_lexicon.py; never hand-edit).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEXICON = ROOT / "data" / "pronunciation-lexicon.json"
SOURCE = ROOT / "assets" / "tts-lexicon.js"
PLACEHOLDER = b'"__RCM_TTS_LEXICON__"'


def compact():
    """{"v":1,"langs":{"en":[[term, flags, device, ipa, piperText], ...]}}; flags: 1 case-sensitive, 2 no plural."""
    data = json.loads(LEXICON.read_text(encoding="utf-8"))
    langs = {}
    for lang, rows in data.get("langs", {}).items():
        out = []
        for e in rows:
            flags = (1 if e.get("case") else 0) | (2 if e.get("plural") is False else 0)
            row = [e["term"], flags, e.get("device") or 0, e.get("piper_ipa") or 0, e.get("piper_text") or 0]
            while len(row) > 2 and row[-1] == 0:
                row.pop()
            out.append(row)
        if out:
            langs[lang] = out
    return {"v": data.get("version", 1), "langs": langs}


def bundle_source():
    """assets/tts-lexicon.js with the dictionary written in (bytes)."""
    src = SOURCE.read_bytes()
    if PLACEHOLDER not in src:
        raise SystemExit("assets/tts-lexicon.js: placeholder " + PLACEHOLDER.decode() + " not found")
    blob = json.dumps(compact(), ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return src.replace(PLACEHOLDER, blob, 1)


if __name__ == "__main__":
    c = compact()
    print({l: len(v) for l, v in c["langs"].items()}, len(bundle_source()), "bytes bundled")
