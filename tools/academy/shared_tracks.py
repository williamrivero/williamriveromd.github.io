"""Academy tracks whose modules share one set of page addresses (Dr. Rivero, Dec 25-26 2026).

Nephrology Nursing is an umbrella page with no modules of its own. Its two generated tracks, Nephrology Nursing Core and
Hemodialysis Nursing, are made of the nephrology-nursing-NN-*.html pages; tools/nursing/content/tracks.py says which page
belongs to which track, in what order, and the number a learner sees. Those addresses, and the saved progress kept under
"nephrology-nursing", never change. Every Academy patcher that lists a track's modules asks modules_of() here instead of
globbing "<hub>-NN-*.html", so a track is never mistaken for the whole umbrella.
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("nursing_tracks", ROOT / "tools/nursing/content/tracks.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)

STORE = "nephrology-nursing"                 # file prefix of the shared pages = key of the saved progress
UMBRELLA = T.UMBRELLA["slug"]
BY_SLUG = {t["slug"]: k for k, t in T.TRACKS.items()}
_MOD = re.compile(rf"^{STORE}-(\d\d)-")


def is_copy(name):
    return bool(re.search(r" \d+(\.[^.]+)?$", name))


def is_shared(stem):
    return stem in BY_SLUG


def modules_of(stem, folder):
    """Module pages of the track whose hub is <stem>.html, in the track's own order ([] for the umbrella)."""
    folder = Path(folder)
    if stem == UMBRELLA:
        return []
    if stem not in BY_SLUG:
        return sorted(f for f in folder.glob(stem + "-[0-9][0-9]-*.html") if not is_copy(f.name))
    out = []
    for i in T.seq(BY_SLUG[stem]):
        f = next((f for f in sorted(folder.glob(f"{STORE}-{i}-*.html")) if not is_copy(f.name)), None)
        if f is None:
            raise SystemExit(f"{stem}: module page {STORE}-{i}-*.html is missing in {folder}")
        out.append(f)
    return out


def store_of(stem):
    """Key the track's module quizzes, study time and sign-off dates are saved under."""
    return STORE if stem in BY_SLUG else stem


def module_id(name):
    """'07' for nephrology-nursing-07-....html when it belongs to a shared track, else None."""
    m = _MOD.match(name)
    return m.group(1) if m and m.group(1) in T.TRACK_OF else None


def track_slug(name):
    """Track slug of a shared module page, else None."""
    i = module_id(name)
    return T.TRACKS[T.TRACK_OF[i]]["slug"] if i else None


def label(nn):
    """Number shown to the learner: '4', or 'A1' for an advanced module."""
    n, adv = T.number(nn)
    return ("A%d" if adv else "%d") % n


def place(name):
    """(position, total) of a shared module page in its track, advanced modules last."""
    i = module_id(name)
    seq = list(T.seq(T.TRACK_OF[i]))
    return seq.index(i) + 1, len(seq)
