#!/usr/bin/env python3
"""Mark the reading area of older guides with data-rc-main (Dr. Rivero, Nov 29 2026). Idempotent.

Template guides keep their text in <main class="container">, which Focus Mode (assets/academy-focus.js) uses as the
reading area. About 30 older guides were built differently: separate Patient / Clinician pages, a <main> with no class,
sections straight in <body>, or their own section bars (algo-nav, toc). Rather than rebuild them, this patcher adds the
attribute data-rc-main to the element(s) that hold the reading text, so Focus Mode can narrow, enlarge and track them:

  * every <main> in the page (one per audience view on two-page guides);
  * a view with no <main>: the parent of its content sections (or each section, when they sit directly in <body>).

A "view" is a top-level div.mode-patient / div.mode-physician when the guide has them, else the whole body. Only the
opening tags get the attribute; nothing else in the file changes. tools/academy/apply_focus.py tags a guide when it has
<main class="container"> or data-rc-main.

    python3 patch_reading_roots.py            # apply to every eligible guide whose <body> has no <main class="container">
    python3 patch_reading_roots.py --dry-run  # list the elements it would mark
    python3 patch_reading_roots.py --guide hivan-hiv-kidney-disease.html
"""
import importlib.util, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GUIDES = ROOT / "guides"
SKIP = {"kidney-physiology.html"}   # immersive reference page: left as it is (Dr. Rivero, Nov 29 2026)
VOID = {"br", "img", "meta", "link", "input", "hr", "source", "wbr", "area", "col", "embed", "param", "track"}
CONTENT_SECTION = re.compile(r"\b(section|gs|algo-section)\b")
NOT_CONTENT = re.compile(r"\b(hero|md-hero|ref-section|glossary-section|related-guides)\b")

spec = importlib.util.spec_from_file_location("patch_symptom_widget", ROOT / "patch_symptom_widget.py")
_w = importlib.util.module_from_spec(spec); spec.loader.exec_module(_w)


class Tree(HTMLParser):
    """Element tree with source offsets of each start tag (enough to add one attribute in place)."""
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.text = text
        self.lines = [0]
        for m in re.finditer("\n", text):
            self.lines.append(m.end())
        self.root = {"tag": "#root", "attrs": {}, "kids": [], "parent": None, "start": -1}
        self.cur = self.root
        self.raw = 0
        self.feed(text)

    def pos(self):
        ln, col = self.getpos()
        return self.lines[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        if self.raw:
            return
        node = {"tag": tag, "attrs": dict(attrs), "kids": [], "parent": self.cur, "start": self.pos()}
        self.cur["kids"].append(node)
        if tag in ("script", "style", "template", "noscript"):
            self.raw += 1 if tag == "template" else 0
        if tag not in VOID:
            self.cur = node

    def handle_endtag(self, tag):
        if tag == "template" and self.raw:
            self.raw -= 1
        if self.raw:
            return
        n = self.cur
        while n is not None and n["tag"] != tag:
            n = n["parent"]
        if n is not None and n["parent"] is not None:
            self.cur = n["parent"]


def walk(n):
    for k in n["kids"]:
        yield k
        yield from walk(k)


def cls(n):
    return n["attrs"].get("class") or ""


def walk_except(n, skip):
    for k in n["kids"]:
        if k in skip:
            continue
        yield k
        yield from walk_except(k, skip)


def targets(tree):
    body = next((n for n in walk(tree.root) if n["tag"] == "body"), None)
    if body is None:
        return []
    def is_view(k):   # a whole audience page: div.mode-patient / div.mode-physician holding sections, <main> or a container
        return (k["tag"] == "div" and re.search(r"\bmode-(patient|physician)\b", cls(k)) and "hero-abstract" not in cls(k)
                and any(x["tag"] in ("section", "main") or "container" in cls(x).split() for x in walk(k)))
    views = [k for k in walk(body) if is_view(k) and not any(is_view(p) for p in ancestors(k, body))]
    out = []
    # each audience view, then whatever sits outside them (sections straight in <body>)
    for v, nodes in [(v, list(walk(v))) for v in views] + [(body, list(walk_except(body, views)))]:
        mains = [k for k in nodes if k["tag"] == "main"]
        out += mains
        secs = [k for k in nodes if k["tag"] == "section" and not NOT_CONTENT.search(cls(k))
                and (CONTENT_SECTION.search(cls(k)) or k["attrs"].get("id"))]
        secs = [s for s in secs if not any(a["tag"] in ("section", "main") for a in ancestors(s, v))]   # outermost, outside any <main>
        parents = []
        for s in secs:
            par = s["parent"]
            if par is body:
                parents.append(s)
            elif par not in parents and par not in out:
                parents.append(par)
        out += parents
        if v is not body and not mains and not parents:   # a view whose blocks are divs (e.g. div#pew, div#screening)
            box = next((k for k in nodes if k["tag"] == "div" and "container" in cls(k).split()), None)
            out.append(box or v)
    # never nest marks (zoom would compound): keep the innermost when one mark holds another
    return [n for n in out if not any(o is not n and n in ancestors_set(o) for o in out)]


def ancestors_set(n):
    s, p = [], n["parent"]
    while p is not None:
        s.append(p); p = p["parent"]
    return s


def ancestors(n, stop):
    p = n["parent"]
    while p is not None and p is not stop:
        yield p
        p = p["parent"]


def patch(text):
    tree = Tree(text)
    body = next((n for n in walk(tree.root) if n["tag"] == "body"), None)
    if body is not None and any(k["tag"] == "main" and "container" in cls(k).split() for k in body["kids"]) and not any(
            k["tag"] == "section" and CONTENT_SECTION.search(cls(k)) and not NOT_CONTENT.search(cls(k)) for k in body["kids"]):
        return text, []   # template guide: all reading text in <main class="container"> directly in <body>
    picks = [t for t in targets(tree) if "data-rc-main" not in t["attrs"]]
    for t in sorted(picks, key=lambda t: -t["start"]):
        i = t["start"] + 1 + len(t["tag"])
        assert text[t["start"]:i].lower() == "<" + t["tag"], text[t["start"]:t["start"] + 20]
        text = text[:i] + " data-rc-main" + text[i:]
    return text, [f'{t["tag"]}.{cls(t).split(" ")[0]}#{t["attrs"].get("id") or ""}' for t in picks]


def main():
    dry = "--dry-run" in sys.argv
    only = sys.argv[sys.argv.index("--guide") + 1] if "--guide" in sys.argv else None
    n = 0
    for f in sorted(GUIDES.glob("*.html")):
        if (only and f.name != only) or f.name in SKIP or not _w.eligible(f.name):
            continue
        old = f.read_text(encoding="utf-8")
        new, marked = patch(old)
        if new != old:
            n += 1
            print(f"{f.name}: {', '.join(marked)}")
            if not dry:
                f.write_text(new, encoding="utf-8")
    print(f"reading roots: {n} guide(s) " + ("would be " if dry else "") + "marked")


if __name__ == "__main__":
    main()
