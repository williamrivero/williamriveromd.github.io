"""List the English blocks of an Academy module that still need Taglish (Dec 12 2026, Dr. Rivero: reading sections only).

Scope: the hero subtitle, then every block from the first section after the hero up to (not including) the quiz,
skills/competency checklists, practice and further-reading sections. Quizzes, glossary and references stay English.
Writes data/academy-tl/todo/<stem>.json: {"page", "voice", "blocks": [[english_outer_html, ""], ...]} with the blocks
that data/academy-tl/<stem>.json does not translate yet. A translator fills the second item of each pair with the
Taglish outer HTML (same tag and attributes, same inline markup), then tools/academy/taglish_merge.py merges it.

    python3 tools/academy/taglish_todo.py academy/hemodialysis-technician-02-*.html
    python3 tools/academy/taglish_todo.py --track hemodialysis-technician

Phase 2 (Dec 13 2026, Dr. Rivero: quizzes and the rest of each module too; glossary and references stay English):
--all widens the scope to everything from the first section to </main> (quizzes: question stems, answer choices and
rationales; skills/competency checklists, practice, further reading). Blocks inside the quiz form or a skills/competency
section are marked "inline" (third item): apply_taglish.py then puts the Taglish as a span INSIDE the element, so the
quiz markup, its ids and the checklist rows stay single (academy-review.js, academy-skills.js and apply_placement.py
read only the English span).

    python3 tools/academy/taglish_todo.py --all --track philhealth-claims
"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "academy-tl"
STOP = {"skills", "quiz", "competencies", "practice", "reading"}
LEAF = {"p", "li", "h2", "h3", "h4", "td", "th", "figcaption", "summary", "dt", "dd"}
DIVS = re.compile(r"\b(section-tag|tc-keyp|tc-plain|tc-cards|tc-viz-title|tc-warn|tc-tip|nc-callout|callout)\b")
ALL = False                                     # --all: phase 2 scope
LEAF2 = LEAF | {"legend", "label", "button"}
DIVS2 = re.compile(DIVS.pattern[:-3] + "|nc-rat)\\b")
INLINE_SEC = re.compile(r"^(skills|competencies)")
# blocks other generators own (Atlas cards, quick-card links, team-drill callout, pager, placement banner): never translate
SKIP_CLS = re.compile(r"\b(atlas-see|eqc-|xrole|cross-role|nc-nextprev|nc-np|rcm-|kp-vid)")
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
        leaf, divs = (LEAF2, DIVS2) if ALL else (LEAF, DIVS)
        while self.stack:
            tt, a, p = self.stack.pop()
            if tt != t:
                continue
            cls = a.get("class") or ""
            hit = t in leaf or (t == "div" and divs.search(cls))
            inside = any(x[0] in leaf or (x[0] == "div" and divs.search(x[1].get("class") or "")) for x in self.stack)
            stop = ("nav", "script", "style", "button") + (() if ALL else ("form",))
            if t == "button" and not any(x[0] == "form" for x in self.stack):
                break                                      # only the quiz's own buttons
            bad = (any(x[0] in stop for x in self.stack) or "lang-hidden" in cls
                   or any("data-lang" in x[1] or SKIP_CLS.search(x[1].get("class") or "") for x in self.stack + [(t, a)]))
            if hit and not inside and not bad and "data-lang" not in a:
                secs = [x[1].get("id") or "" for x in self.stack if x[0] == "section"]
                inl = any(x[0] == "form" for x in self.stack) or any(INLINE_SEC.match(s) for s in secs)
                self.spans.append((p, self.getpos(), inl))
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
    if ALL:
        stop = text.find("</main>") if "</main>" in text else len(text)
    seg = text[first.start():stop]
    f = Finder(); f.feed(seg)
    off = offsets(seg)
    out = [(hero.group(0), False)] if hero and 'data-lang' not in hero.group(0) else []
    seen = {o for o, _ in out}
    for (l1, c1), (l2, c2), inl in f.spans:
        a = off[l1 - 1] + c1
        b = seg.index(">", off[l2 - 1] + c2) + 1
        o = seg[a:b]
        bare = re.sub(r'<span class="nc-qn">.*?</span>', "", o, flags=re.S)
        if ALL and re.search(r"<(input|select|textarea|button)\b", o[o.index(">") + 1:]):
            continue                                   # a control inside the block would be hidden with the English
        if "data-lang" not in o and re.search(r"[A-Za-z]", re.sub(r"<[^>]+>|&[a-z]+;", "", bare)) and o not in seen:
            seen.add(o)
            out.append((o, inl))
    return out


def voice(stem):
    for k, v in TRACK_VOICE.items():
        if stem.startswith(k):
            return v
    return ""


def main():
    global ALL
    args = sys.argv[1:]
    if args[:1] == ["--all"]:
        ALL, args = True, args[1:]
    if args[:1] == ["--track"]:
        pages = sorted((ROOT / "academy").glob(args[1] + "-[0-9][0-9]-*.html"))
    else:
        pages = [Path(p).resolve() for p in args]
    todo_dir = DATA / ("todo2" if ALL else "todo")
    todo_dir.mkdir(parents=True, exist_ok=True)
    for page in pages:
        text = page.read_text(encoding="utf-8")
        done = DATA / (page.stem + ".json")
        have = {b[0] for b in json.loads(done.read_text(encoding="utf-8"))["blocks"]} if done.exists() else set()
        todo = [[b, ""] + (["inline"] if inl else []) for b, inl in blocks(text) if b not in have]
        out = todo_dir / (page.stem + ".json")
        out.write_text(json.dumps({"page": "academy/" + page.name, "voice": voice(page.stem), "blocks": todo},
                                  ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{page.name}: {len(todo)} blocks, {sum(len(re.sub('<[^>]+>', '', b[0])) for b in todo):,} characters to translate")


if __name__ == "__main__":
    main()
