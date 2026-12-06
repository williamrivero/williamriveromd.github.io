"""Nephrology Visual Atlas: kidney biopsy pathology case viewer (Nov 29 2026). Writes guides/nephrology-atlas-pathology.html.

Same viewer as the radiology cases (build_radiology.py: CSS, JS and page shell are reused). Cases:
tools/atlas/pathology_cases.py. Images: open-licensed originals kept byte-identical in data/atlas-pathology/originals/
(SHA-256 in manifest.csv); web copies images/atlas-pathology/<id>.webp (max 1600 px) and <id>-thumb.webp (480 px).
Markers are an HTML overlay, never drawn into the picture. Credits: Wikimedia Commons author/license, or the open-access
article (authors, journal, figure, DOI) for PubMed Central figures, from data/atlas-pathology/sources-pilot.json.
Run after editing the cases; then patch_theme_modes.py and patch_site_nav.py.
    python3 tools/atlas/build_pathology.py [--check]
"""
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from pathology_cases import CASES, GROUPS  # noqa: E402
import build_radiology as R  # noqa: E402
from PIL import Image  # noqa: E402

PAGE = ROOT / "guides" / "nephrology-atlas-pathology.html"
INDEX = True
TITLE = "Kidney biopsy · Nephrology Visual Atlas"
CHANGES = "Changes: resized for the web; numbered markers are a separate overlay added by renalcarematters.com."

JS = R.JS.replace(" · Radiology · ", " · Kidney biopsy · ")
JS = re.sub(r"function creditHTML\(c\)\{.*?\}\n", "function creditHTML(c){return c.cred;}\n", JS, count=1, flags=re.S)
assert "return c.cred" in JS


def lic_link(lic):
    u = R.LIC.get(lic, "")
    return f'<a href="{u}" rel="license noopener" target="_blank">{html.escape(lic)}</a>' if u else html.escape(lic)


def credit(s, fig=None):
    if s.get("pmc"):
        cit = html.escape(s["citation"])
        return (f'Figure: {cit} ({html.escape(fig or s["figure"].split(" (")[0])}). '
                f'<a href="https://doi.org/{s["doi"]}" target="_blank" rel="noopener">doi:{s["doi"]}</a> · '
                f'<a href="{s["page"]}" target="_blank" rel="noopener">PubMed Central</a> · {lic_link(s["license"])}. '
                f'Arrows, asterisks and panel letters are the authors\'. {CHANGES}')
    return (f'Image: {html.escape(s["author"])} · <a href="{s["page"]}" target="_blank" rel="noopener">Wikimedia Commons</a> · '
            f'{lic_link(s["license"])}. {CHANGES}')


def main():
    check = "--check" in sys.argv
    src = {i["id"]: i for i in json.loads((ROOT / "data/atlas-pathology/sources-pilot.json").read_text())["items"]}
    gname = dict(GROUPS)
    data = []
    PL = R.plate_links("px")
    bad = set(PL) - {c["id"] for c in CASES}
    if bad:
        sys.exit(f"crosslinks: unknown pathology case(s) {sorted(bad)}")
    for c in CASES:
        s = src.get(c["id"]) or src[c["id"].replace("-figure-2", "")]
        fig = "Figure 2" if c["id"].endswith("-figure-2") else ("Figure 1" if c["id"] == "path-oxalate" else None)
        w, h = Image.open(ROOT / f"images/atlas-pathology/{c['id']}.webp").size
        data.append(dict(id=c["id"], g=c["g"], gname=gname[c["g"]], title=c["title"], short=c["short"],
                         findings=c["findings"], why=c["why"], teach=c["teach"], markers=c["markers"],
                         img=f"/images/atlas-pathology/{c['id']}.webp", thumb=f"/images/atlas-pathology/{c['id']}-thumb.webp",
                         full=f"/images/atlas-pathology/{c['id']}.webp", w=w, h=h, alt=f"Kidney biopsy: {c['title']}",
                         cred=credit(s, fig), plates=PL.get(c["id"], [])))
    t3 = R.SRC3D.read_text(encoding="utf-8")
    head = t3[t3.index("<head>") + 6:t3.index("<style>")]
    head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head)
    desc = ("Real kidney biopsy images from open-licensed sources: normal glomerulus, minimal change disease, FSGS, membranous, "
            "IgA, lupus, crescentic and diabetic kidney disease, tubular and vascular injury, and transplant pathology.")
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', head)
    head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="' + ("index, follow" if INDEX else "noindex, follow") + '">', head)
    head = head.replace("nephrology-atlas-3d", "nephrology-atlas-pathology")
    head = re.sub(r'(og:title|twitter:title)" content="[^"]*"', rf'\1" content="{TITLE}"', head)
    head = re.sub(r'og:description" content="[^"]*"', 'og:description" content="Real kidney biopsy cases. Read the slide, reveal the findings, then quiz yourself."', head)
    head = re.sub(r'og:image:alt" content="[^"]*"', 'og:image:alt" content="Kidney biopsy micrographs with numbered markers"', head)
    head = re.sub(r"<script type=\"application/ld\+json\">.*?</script>\n?", "", head, flags=re.S)
    hdr = t3[t3.index('<header class="site-header">'):t3.index("</header>") + 9]
    n = len(data)
    body = f"""<body>

{hdr}

{R.SH.hero("px", "Kidney biopsy <em>cases</em>", f"{n} real biopsy images from open-licensed sources: light microscopy, immunostains, immunofluorescence and electron microscopy. Read each slide yourself, then turn on the markers and the findings.", [(n, "slides"), ("", "Light, immunofluorescence, electron"), ("", "Explore, flashcards, quiz")])}

<div class="rx-modes" role="group" aria-label="Study mode"><button type="button" data-m="explore" aria-pressed="true">Explore</button><button type="button" data-m="flash" aria-pressed="false">Flashcards</button><button type="button" data-m="quiz" aria-pressed="false">Quiz me</button></div>

<div id="rx" class="rx-mode-explore">
  <nav class="rx-list" aria-label="Cases">{R.search_html("cases", "Search the cases", "Search the biopsy cases")}<div class="rx-sets"></div></nav>
  <div class="rx-stage">
    <div class="rx-fig"><img src="{data[0]['img']}" width="{data[0]['w']}" height="{data[0]['h']}" alt="{html.escape(data[0]['alt'])}"></div>
    <div class="rx-tools"><button type="button" data-t="mk" aria-pressed="true">Markers</button><button type="button" data-t="lab" aria-pressed="true">Names</button></div>
    <div class="rx-credit"></div>
  </div>
  <aside class="rx-info" aria-live="polite"></aside>
</div>

<section class="rx-how">
  <details>
    <summary>How to study the biopsy cases</summary>
    <ul>
      <li><b>Explore:</b> pick a case, read the slide first, then use the numbered markers, the findings and the teaching points. Tap the image to see it full screen.</li>
      <li><b>Flashcards:</b> the markers and names hide. Decide what is abnormal and where, then reveal the answer.</li>
      <li><b>Quiz me:</b> eight questions per round, alternating "Name it" (pick the diagnosis) and "Find it" (tap the finding).</li>
      <li>Every image is a real biopsy shared under an open license; the credit line under each image names the author or article and the license. Journal figures keep their authors' arrows and panel letters. The findings describe only what each image shows and its source's own label. A biopsy diagnosis always combines light microscopy, immunofluorescence, electron microscopy and the clinical picture; this page teaches pattern reading and does not replace a pathologist's report.</li>
    </ul>
  </details>
</section>

<footer class="atlas-footer">
  <div>Nephrology Visual Atlas · Kidney biopsy cases<br>Images remain under their own licenses (credited on each case)</div>
  <div style="text-align:right">© 2026 renalcarematters.com<br><a href="/terms">Terms of use</a></div>
</footer>

<button id="darkToggle" type="button" aria-label="Appearance"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>
<script type="application/json" id="rx-data">{json.dumps(dict(groups=GROUPS, cases=data), ensure_ascii=False).replace("</", "<\\/")}</script>
<script>{JS}</script>
</body>
</html>
"""
    out = "<!DOCTYPE html>\n<html lang=\"en\">\n<head>" + head + "<style>" + R.CSS + "</style>\n" + R.SH.style_tag() + "\n</head>\n" + body
    old = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""
    m = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", old, re.S)
    if m:
        out = re.sub(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", lambda _: m.group(0), out, flags=re.S)
    out = R.keep_late_tags(out, old)
    from section_composition import apply as apply_section
    out = apply_section(out, "px")
    if check:
        sys.exit(0 if out == old else 1)
    if out != old:
        PAGE.write_text(out, encoding="utf-8")
    print(f"pathology: {n} cases -> {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
