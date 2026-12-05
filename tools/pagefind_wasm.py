"""Keep the committed Pagefind WebAssembly files when the Pagefind version has not changed (Dec 5 2026).

The wasm.<lang>.pagefind files are the search runtime, not index data. Each platform's pagefind binary carries its
own build of them, so the same Pagefind version (1.6.0) writes different bytes on the Mac (arm64) and on the Linux
CI runner: every Mac regeneration and every CI regeneration flipped academy/pagefind/wasm.*.pagefind and
journal-club/pagefind/wasm.*.pagefind (and the Schola offline list that hashes them) back and forth.

Usage in an index builder:

    snap = pagefind_wasm.snapshot(OUT)      # before the old index folder is removed
    ... write the new index into OUT ...
    pagefind_wasm.restore(OUT, snap)        # same version: put the committed runtime back

A new Pagefind version writes a new pagefind-entry.json "version", and then the new runtime is kept.
"""
import json
from pathlib import Path


def _version(folder: Path):
    entry = folder / "pagefind-entry.json"
    try:
        return json.loads(entry.read_text(encoding="utf-8")).get("version")
    except (OSError, ValueError):
        return None


def snapshot(folder: Path):
    folder = Path(folder)
    return _version(folder), {p.name: p.read_bytes() for p in folder.glob("wasm.*.pagefind")}


def restore(folder: Path, snap) -> int:
    """Returns how many runtime files were put back."""
    folder = Path(folder)
    version, files = snap
    if not version or _version(folder) != version:
        return 0
    n = 0
    for name, data in files.items():
        p = folder / name
        if p.exists() and p.read_bytes() != data:
            p.write_bytes(data)
            n += 1
    return n
