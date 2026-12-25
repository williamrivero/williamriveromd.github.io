"""Nephrology Nursing is the umbrella; each track under it stands on its own (Dr. Rivero, Dec 25-26 2026).

A module belongs to exactly one track and is numbered inside that track, from 1. The two-digit module ids and the page
addresses (nephrology-nursing-NN-...) never change, so saved progress, notes and links keep working; only the number a
reader sees changes. Content files keep writing "Module 9" for module id 09; relabel() turns it into the number of the
track, and names the track when the reference leaves it. "Module 5 of this track" is already a track number and stays.
"""
import re

UMBRELLA = {"slug": "nephrology-nursing", "title": "Nephrology Nursing"}

TRACKS = {
    "core": {
        "slug": "nephrology-nursing-core", "title": "Nephrology Nursing Core", "short": "Core track",
        "mods": ["01", "02", "15", "03", "04", "05", "10", "11", "16", "17"], "advanced": [],
        "exam_draw": 40,
    },
    "hd": {
        "slug": "hemodialysis-nursing", "title": "Hemodialysis Nursing", "short": "Hemodialysis track",
        "mods": ["06", "07", "08", "09", "19", "20", "21", "22", "23", "24", "25", "14", "18", "12"],
        "advanced": ["13", "26"], "exam_draw": 48,
    },
}
TRACK_OF = {i: k for k, t in TRACKS.items() for i in t["mods"] + t["advanced"]}


def seq(key):
    return TRACKS[key]["mods"] + TRACKS[key]["advanced"]


def number(mid):
    """(position, is_advanced) of a module inside its own track."""
    t = TRACKS[TRACK_OF[mid]]
    return (t["advanced"].index(mid) + 1, True) if mid in t["advanced"] else (t["mods"].index(mid) + 1, False)


def label(mid, frm=None):
    """'Module 4', 'Advanced Module 1', or with the track named when the reader comes from another track."""
    n, adv = number(mid)
    s = f"{'Advanced Module' if adv else 'Module'} {n}"
    key = TRACK_OF[mid]
    return s if frm in (None, key) else f"{TRACKS[key]['short']} {s}"


def _join(xs):
    return xs[0] if len(xs) == 1 else (" and ".join(xs) if len(xs) == 2 else ", ".join(xs[:-1]) + ", and " + xs[-1])


_REF = re.compile(r"\b(?:Core |Advanced )?Modules? (\d{1,2}(?:(?:, and |, | and )\d{1,2})*)(?!\d)(?! of (?:this|the) track)")
_FOREIGN = re.compile(r'(<a\b[^>]*href="(?!nephrology-nursing-\d\d-)[^"]*"[^>]*>.*?</a>)', re.S)


def relabel(text, frm):
    """Module ids written in the content -> the numbers readers see in track `frm`. Links to other courses are left alone."""
    def one(m):
        ids = [f"{int(x):02d}" for x in re.findall(r"\d+", m.group(1))]
        if any(i not in TRACK_OF for i in ids):
            return m.group(0)
        groups = []
        for i in ids:
            k = (TRACK_OF[i], number(i)[1])
            if groups and groups[-1][0] == k:
                groups[-1][1].append(i)
            else:
                groups.append((k, [i]))
        out = []
        for (key, adv), g in groups:
            nums = [str(number(i)[0]) for i in g]
            word = ("Advanced Module" if adv else "Module") + ("s" if len(g) > 1 else "")
            out.append(("" if key == frm else TRACKS[key]["short"] + " ") + f"{word} {_join(nums)}")
        return _join(out)
    text = text.replace(" of the Nephrology Nursing & Hemodialysis self-study series",
                        f" of the {TRACKS[frm]['title']} track" if frm else " of the series")
    parts = _FOREIGN.split(text)
    return "".join(p if i % 2 else _REF.sub(one, p) for i, p in enumerate(parts))


def relabel_tree(o, frm):
    if isinstance(o, str):
        return relabel(o, frm)
    if isinstance(o, list):
        return [relabel_tree(v, frm) for v in o]
    if isinstance(o, tuple):
        return tuple(relabel_tree(v, frm) for v in o)
    if isinstance(o, dict):
        return {k: (v if k in ("flags", "flag", "slug", "id") else relabel_tree(v, frm)) for k, v in o.items()}
    return o
