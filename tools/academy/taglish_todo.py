"""List the English blocks of an Academy module that still need Taglish (Dec 12 2026, Dr. Rivero: reading sections only).

Scope: the hero subtitle, then every block from the first section after the hero up to (not including) the quiz,
skills/competency checklists, practice and further-reading sections. Quizzes, glossary and references stay English.
Writes data/academy-tl/todo/<stem>.json: {"page", "voice", "blocks": [[english_outer_html, ""], ...]} with the blocks
that data/academy-tl/<stem>.json does not translate yet. A translator fills the second item of each pair with the
Taglish outer HTML (same tag and attributes, same inline markup), then tools/academy/taglish_merge.py merges it.

    python3 tools/academy/taglish_todo.py academy/hemodialysis-technician-02-*.html
    python3 tools/academy/taglish_todo.py --track hemodialysis-technician
"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "academy-tl"
STOP = {"skills", "quiz", "competencies", "practice", "reading"}
LEAF = {"p", "li", "h2", "h3", "h4", "td", "th", "figcaption", "summary", "dt", "dd"}
DIVS = re.compile(r"\b(section-tag|tc-keyp|tc-plain|tc-cards|tc-viz-title|tc-warn|tc-tip|nc-callout|callout)\b")
VOID = {"br", "img", "hr", "input", "source", "meta", "link", "wbr", "col"}
sys.path.insert(0, str(ROOT / "tools" / "tts"))
from build_tl_audio import TRACK_VOICE  # noqa: E402


class Finder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.stack, self.spans, self.skip = [], [], 0

    def handle_starttag(self, t, a):
        if t in VOID:
            return
        a = dict(a)
        self.stack.append((t, a, self.getpos()))

    def handle_endtag(self, t):
        while self.stack:
            tt, a, p = self.stack.pop()
            if tt != t:
                continue
            cls = a.get("class") or ""
            hit = t in LEAF or (t == "div" and DIVS.search(cls))
            inside = any(x[0] in LEAF or (x[0] == "div" and DIVS.search(x[1].get("class") or "")) for x in self.stack)
            bad = any(x[0] in ("nav", "form", "script", "style", "button") for x in self.stack) or "lang-hidden" in cls
            if hit and not inside and not bad and "data-lang" not in a:
                self.spans.append((p, self.getpos()))
            break


def offsets(text):
    out, n = [0], 0
    for line in text.split("\n"):
        n += len(line) + 1
        out.append(n)
    return out


def blocks(text):
    hero = re.search(r'<p class="hero-sub[^"]*">.*?</p>', text, re.S)
    first = re.search(r'<section[^>]*\bid="[^"]+"', text)
    stop = min([m.start() for m in re.finditer(r'<section[^>]*\bid="([^"]+)"', text) if m.group(1) in STOP] or [len(text)])
    seg = text[first.start():stop]
    f = Finder(); f.feed(seg)
    off = offsets(seg)
    out = [hero.group(0)] if hero and 'data-lang' not in hero.group(0) else []
    for (l1, c1), (l2, c2) in f.spans:
        a = off[l1 - 1] + c1
        b = seg.index(">", off[l2 - 1] + c2) + 1
        o = seg[a:b]
        if "data-lang" not in o and re.sub(r"<[^>]+>|&[a-z]+;|\s", "", o) and o not in out:
            out.append(o)
    return out


def voice(stem):
    for k, v in TRACK_VOICE.items():
        if stem.startswith(k):
            return v
    return ""


def main():
    args = sys.argv[1:]
    if args[:1] == ["--track"]:
        pages = sorted((ROOT / "academy").glob(args[1] + "-[0-9][0-9]-*.html"))
    else:
        pages = [Path(p).resolve() for p in args]
    (DATA / "todo").mkdir(parents=True, exist_ok=True)
    for page in pages:
        text = page.read_text(encoding="utf-8")
        done = DATA / (page.stem + ".json")
        have = {e for e, _ in json.loads(done.read_text(encoding="utf-8"))["blocks"]} if done.exists() else set()
        todo = [[b, ""] for b in blocks(text) if b not in have]
        out = DATA / "todo" / (page.stem + ".json")
        out.write_text(json.dumps({"page": "academy/" + page.name, "voice": voice(page.stem), "blocks": todo},
                                  ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{page.name}: {len(todo)} blocks, {sum(len(re.sub('<[^>]+>', '', b)) for b, _ in todo):,} characters to translate")


if __name__ == "__main__":
    main()
