""""See it in the Atlas": plate cards in guides and Academy modules (Dr. Rivero, Nov 29 2026). Idempotent.

Guides: the plates whose "Read more in the guides" list (tools/atlas/atlas_extras.json) names that guide, the plates
that list it first coming first; up to 4. Academy modules (file names with -NN-): tools/atlas/atlas_academy_match.py
(guide links + the plate title's words in the module text); up to 3. The block sits at the end of <main> (before the
module pager in the Academy), between ATLAS-LINKS markers, with its own small <style>; thumbnails come from
build_atlas.thumb() (images/atlas-thumbs/<stem>.<hash>.webp). Guides with language chips get EN/TL/CEB/KAP labels.

    python3 patch_atlas_links.py            # guides/ and academy/
    python3 patch_atlas_links.py --check    # exit 1 if any page would change
    python3 patch_atlas_links.py --report   # list pages and their plates
The sitemap workflow and tools/academy/publish_academy.py run it.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools" / "atlas"))
import build_atlas as BA  # noqa: E402
import atlas_academy_match as AM  # noqa: E402

CHECK = "--check" in sys.argv
REPORT = "--report" in sys.argv
START, END = "<!-- ATLAS-LINKS-START -->", "<!-- ATLAS-LINKS-END -->"
TAB = {"anatomy": "Anatomy", "physiology": "Physiology", "conditions": "Pathology", "body": "Kidney & the Body",
       "algorithms": "Algorithms & Maps", "procedures": "Interventions", "landmarks": "Landmark Trials",
       "resuscitation": "Resuscitation & Emergencies", "embryology": "Embryology"}
CSS = ("<style id=\"atlas-see-css\">.atlas-see{max-width:860px;margin:28px auto 8px;padding:18px 20px;border:1px solid #e2d6ea;"
       "border-radius:14px;background:linear-gradient(180deg,#faf6fc,#fff)}.atlas-see h2{font:800 1.15rem/1.3 Inter,system-ui,sans-serif;"
       "color:#3b1f4a;margin:0 0 4px}.atlas-see .as-lead{font:500 .92rem/1.55 Manrope,system-ui,sans-serif;color:#4b5567;margin:0 0 12px;"
       "text-align:left}.as-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px}"
       ".as-card{display:flex;flex-direction:column;border:1px solid #e2d6ea;border-radius:10px;overflow:hidden;background:#fff;"
       "text-decoration:none!important;color:#1e2a38!important;transition:transform .15s,box-shadow .15s}.as-card:hover,"
       ".as-card:focus-visible{transform:translateY(-2px);box-shadow:0 8px 20px rgba(59,31,74,.16);outline:none}"
       ".as-card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;object-position:top;display:block;background:#f1ecf5}"
       ".as-n{font:800 .66rem/1.2 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7a4b93;padding:8px 10px 0}"
       ".as-t{font:700 .84rem/1.35 Inter,system-ui,sans-serif;padding:3px 10px 10px}.as-all{display:inline-block;margin-top:12px;"
       "font:700 .86rem Inter,system-ui,sans-serif;color:#3b1f4a!important}[data-theme~=\"dark\"] .atlas-see{background:#1a1626;"
       "border-color:#3a2f4d}[data-theme~=\"dark\"] .atlas-see h2{color:#e2c6f3}[data-theme~=\"dark\"] .atlas-see .as-lead{color:#b9c2d3}"
       "[data-theme~=\"dark\"] .as-card{background:#1a2535;border-color:#334155;color:#e6edf6!important}[data-theme~=\"dark\"] .as-n{color:#d9b8ec}"
       "[data-theme~=\"dark\"] .as-all{color:#e2c6f3!important}@media print{.atlas-see{display:none}}</style>")
L = {"h": ("See it in the Atlas", "Tingnan sa Atlas", "Tan-awa sa Atlas", "Lawen king Atlas"),
     "p": ("Illustrated plates on this topic from the Nephrology Visual Atlas, each with teaching points.",
           "Mga ilustrasyon tungkol sa paksang ito mula sa Nephrology Visual Atlas, bawat isa may teaching points.",
           "Mga ilustrasyon bahin niini nga topiko gikan sa Nephrology Visual Atlas, matag usa adunay teaching points.",
           "Deng ilustrasyon tungkol king topic a iti, ibat king Nephrology Visual Atlas, balang metung atin teaching points."),
     "a": ("Open the Atlas ›", "Buksan ang Atlas ›", "Ablihi ang Atlas ›", "Buksan me ing Atlas ›")}


def plates():
    page = BA.PAGE.read_text(encoding="utf-8")
    meta = {}
    for t in BA.parse_tabs(page):
        pass
    for m in re.finditer(r"\{ id:'([a-z]+\d+)', num:'([^']+)', title:'((?:[^'\\]|\\.)*)'.*?webp:'([^']+)'", page):
        meta[m.group(1)] = {"num": m.group(2), "title": m.group(3).replace("\\'", "'"), "webp": m.group(4)}
    s = page.index("const TABS = {")
    for m in re.finditer(r"\n  (\w+): \{", page[s:]):
        pass
    # tab of each plate: the nearest preceding top-level tab key
    keys = [(m.start() + s, m.group(1)) for m in re.finditer(r"\n  ([a-z]+)\s*:\s*\{", page[s:])]
    for pid, d in meta.items():
        pos = page.index("{ id:'%s'" % pid)
        d["tab"] = [k for p, k in keys if p < pos][-1] if any(p < pos for p, _ in keys) else ""
    return meta


def lang(key, multi):
    if not multi:
        return html.escape(L[key][0])
    return "".join(f'<span data-lang="{c}"{"" if c == "en" else " class=\"lang-hidden\""}>{html.escape(t)}</span>'
                   for c, t in zip(("en", "tl", "ceb", "kap"), L[key]))


def block(ids, meta, multi, prefix):
    cards = []
    for pid in ids:
        d = meta[pid]
        th = BA.thumb(d["webp"])
        cards.append(f'<a class="as-card" href="/guides/nephrology-atlas#{pid}"><img src="{th}" alt="" width="480" height="270" '
                     f'loading="lazy" decoding="async"><span class="as-n">Plate {html.escape(d["num"])} · {html.escape(TAB.get(d["tab"], ""))}</span>'
                     f'<span class="as-t">{html.escape(d["title"])}</span></a>')
    return (f'{START}\n<section class="atlas-see" aria-labelledby="atlas-see-h" data-pagefind-ignore>{CSS}'
            f'<h2 id="atlas-see-h">{lang("h", multi)}</h2><p class="as-lead">{lang("p", multi)}</p>'
            f'<div class="as-grid">{"".join(cards)}</div><a class="as-all" href="/guides/nephrology-atlas">{lang("a", multi)}</a></section>\n{END}\n')


def put(s, blk):
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    if not blk:
        return s
    i = s.rfind("</main>")
    if i < 0:
        return None
    j = s.rfind('<div class="nc-nextprev', 0, i)
    if j > 0 and s.rfind("<section", 0, i) < j:   # Academy: before the module pager's section, so the pager stays last
        k = s.rfind("<section", 0, j)
        if k > 0:
            i = k
    return s[:i] + blk + s[i:]


def main():
    meta = plates()
    extras = json.loads(BA.DATA.read_text(encoding="utf-8"))["plates"]
    g2p = {}
    order = list(meta)
    for pid in order:
        for i, g in enumerate(extras.get(pid, {}).get("guides", [])):
            g2p.setdefault(g, []).append((i, order.index(pid), pid))
    todo = []
    for f in sorted((ROOT / "guides").glob("*.html")):
        if f.stem.startswith(("calc-", "nephrology-atlas")) or f.stem in ("index", "calculators"):
            continue
        ids = [p for _, _, p in sorted(g2p.get(f.stem, []))][:4]
        todo.append((f, ids, "glb-en" in f.read_text(encoding="utf-8", errors="ignore")))
    for f in sorted((ROOT / "academy").glob("*.html")):
        if not re.search(r"-\d\d-", f.name) or re.search(r" \d\.html$", f.name):
            continue
        todo.append((f, AM.match(str(f)), False))
    changed = 0
    for f, ids, multi in todo:
        s = f.read_text(encoding="utf-8")
        if not ids and START not in s:
            continue
        out = put(s, block(ids, meta, multi, f.parent.name) if ids else "")
        if out is None:
            continue
        if REPORT and ids:
            print(f.relative_to(ROOT), ids)
        if out != s:
            changed += 1
            if not CHECK and not REPORT:
                f.write_text(out, encoding="utf-8")
    n = sum(1 for _, ids, _ in todo if ids)
    print(f"atlas links: {n} pages with plates, {changed} {'would change' if CHECK else 'updated'}")
    if CHECK and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
