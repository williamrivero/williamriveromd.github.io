#!/usr/bin/env python3
"""One landing page per Academy group (Dec 26 2026, Dr. Rivero: "the tiles of the tracks should have their own landing
pages (Nurses, physicians, etc.)").

Source: data/academy-groups.json (edit that, then run this script; never hand-edit the pages).
  physicians, technicians, ancillary-staff, administrative-staff   written whole, on the published shell of
                                                                    academy/nephrology-nursing.html
  nephrology-nursing                                                built by tools/nursing/track_pages.py; only the block
                                                                    between GROUP-INFO markers is written here
  staff-requirements                                                the same rows for every group, in full tables
  patients-care-partners                                            already the home of its one track; nothing written

    python3 tools/academy/build_groups.py [--check]

Run it after generate_nursing_course.py. Existing publish and modified dates are kept.
"""
import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
ACADEMY = ROOT / "academy"
DATA = ROOT / "data/academy-groups.json"
SHELL = "nephrology-nursing"
SITE = "https://renalcarematters.com"
START, END = "<!-- GROUP-INFO-START -->", "<!-- GROUP-INFO-END -->"
_SRC = json.loads(DATA.read_text(encoding="utf-8"))
GROUPS = _SRC["groups"]
STAFF = _SRC["staff-requirements"]                          # every role in one place, for hiring
WRITTEN = [g for g in GROUPS if "tracks" in g]            # pages this script writes whole
PAGES = tuple(g["slug"] + ".html" for g in WRITTEN) + (STAFF["slug"] + ".html",)

CSS = """<style id="academy-group-css">
.ag-req{border-top:1px solid var(--border)}.ag-req:last-of-type{border-bottom:1px solid var(--border)}
.ag-req summary{cursor:pointer;padding:14px 4px;font:700 16px/1.4 Inter,system-ui,sans-serif;color:var(--text)}
.ag-req ul{margin:0 0 16px;padding-left:22px}.ag-req li{margin:4px 0}
.ag-src{font-size:13.5px;color:var(--text-muted)}
.q-src{display:inline-block;margin-left:4px;padding:0 6px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.03em;color:var(--teal);border:1px solid var(--border)}
.ag-table td small{display:block;margin-top:3px;font-size:13.5px;line-height:1.5;color:var(--text-mid)}
.nt-tracks.ag-n6,.nt-tracks.ag-n3{grid-template-columns:repeat(3,minmax(0,1fr))}.nt-tracks.ag-n4{grid-template-columns:repeat(2,minmax(0,1fr))}.nt-tracks[class*=ag-n] .nt-card{grid-column:auto}
@media (max-width:900px){.nt-tracks.ag-n6,.nt-tracks.ag-n3{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:640px){.nt-tracks[class*=ag-n]{grid-template-columns:minmax(0,1fr)}}
.ag-role td:first-child{width:27%}.ag-role ul{margin:0;padding-left:18px}.ag-role li{margin:3px 0}.section h3.ag-h{margin:30px 0 10px;scroll-margin-top:130px}
.section .ag-next{display:flex;flex-wrap:wrap;gap:8px 22px;margin:0;padding:0;list-style:none}
@media (max-width:640px){.ag-table thead{display:none}.ag-table table,.ag-table tbody,.ag-table tr,.ag-table td{display:block;width:100%!important;min-width:0!important}
.ag-table tr{padding:12px 0;border-bottom:1px solid var(--border)}.ag-table td{border:0!important;padding:3px 14px!important}
.ag-table td[data-l]::before{content:attr(data-l);display:block;font:700 12px/1.6 Inter,system-ui,sans-serif;color:var(--text-muted)}}
</style>"""


RULES = """
  <p><a href="dialysis-regulations.html">Read the rules themselves: Dialysis Rules and Laws, with links to the official copies</a></p>"""
RULES_ON = ("physicians", "administrative")               # the groups that answer for the clinic's license (page: build_regulations.py)


def esc(t):
    return html.escape(t, quote=False)


def table(head, rows):
    out = ['<div class="table-wrap ag-table"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"]
    for r in rows:
        out.append("<tr>" + "".join(f'<td data-l="{h}">{c}</td>' for h, c in zip(head, r)) + "</tr>")
    return "\n".join(out) + "\n</tbody></table></div>"


def info(g):
    """Requirements, onboarding and career moves for one group (moved here from the Academy home page)."""
    req = []
    for role, body in g["qualifications"]:
        name = re.sub(r"<[^>]+>", "", role)
        req.append(f'<details class="ag-req"><summary>{name}</summary>{body.replace(" class=" + chr(34) + "acad-qual" + chr(34), "")}</details>')
    acts = " Republic Act No. 10862." if any("10862" in b for _, b in g["qualifications"]) else ""
    s = f"""<section class="section" id="qualifications">
  <div class="section-tag">Philippine requirements</div>
  <h2>Who can hold each role</h2>
  <p>Open a role to see what the Department of Health (DOH) licensing rules and the Philippine Society of Nephrology (PSN) guidelines ask of it. Where the two differ, both are shown; the PSN guideline is usually the stricter.</p>
{chr(10).join(req)}
  <p><a href="staff-requirements.html">See every role in the unit in one table</a></p>{RULES if g["key"] in RULES_ON else ""}
  <p class="ag-src">Sources: DOH Administrative Order No. 2012-0001, Sec. V.B.2.a; Philippine Society of Nephrology (2024), <em>Guidelines for nephrologists in the operation of hemodialysis clinics</em>, Sec. III.A.{acts} A summary for orientation, not legal advice. Check the current issuances and your unit&rsquo;s license and PhilHealth accreditation.</p>
</section>

<section class="section" id="onboarding">
  <div class="section-tag">For unit leaders and preceptors</div>
  <h2>Onboarding a new hire</h2>
  <p>Give the new staff member the track on day one. Starting with these modules matches the first lessons to the first shifts. It does not replace your unit&rsquo;s orientation or its competency sign-off. The trainer page in each track has printable checklists and a suggested schedule for the preceptor.</p>
{table(["You are hiring", "Start with", "Before working alone"], [[f"{a}<small>{b}</small>", c, d] for a, b, c, d in g["onboarding"]])}
</section>
"""
    if g["new-role"]:
        s += f"""
<section class="section" id="new-role">
  <div class="section-tag">Career moves</div>
  <h2>Moving into a new role</h2>
{table(["Moving from", "Moving to", "Study"], g["new-role"])}
</section>
"""
    return s


def modules(slug):
    n = len([p for p in ACADEMY.glob(f"{slug}-[0-9][0-9]-*.html") if not re.search(r"(?: \d+|-draft)\.html$", p.name)])
    exam = (ACADEMY / f"{slug}-final-exam.html").exists()
    return f"{n} modules" + (", final examination and certificate" if exam else "")


def neighbors(g):
    return "\n".join(f'<li><a href="{x["slug"]}.html">{esc(x["label"])}</a></li>' for x in GROUPS if x is not g)


def main_html(g):
    cards = "\n".join(
        f'  <a class="nt-card" href="{s}.html"><img src="../images/academy/landing/{s}.webp" alt="" width="640" height="360" loading="lazy" decoding="async">'
        f"<span><b>{t}</b><i>{w}</i><small>{modules(s)}</small></span></a>" for s, t, w in g["tracks"])
    return f"""<section class="section" id="tracks">
  <div class="section-tag">Choose your track</div>
  <h2>{g["h2"]}</h2>
  <p>{g["intro"]}</p>
  <div class="nt-tracks ag-n{len(g["tracks"])}">
{cards}
  </div>
</section>

{info(g)}
<section class="section" id="limits">
  <div class="section-tag">Please note</div>
  <h2>What a certificate here means</h2>
  <p>It shows that you studied the track and passed its tests. It is not a license, not proof of competence, and not Continuing Professional Development (CPD) units. What you may do in a unit is set by your own license, the facility, and your supervisors, and skill is signed off in supervised practice.</p>
</section>

<section class="section" id="groups">
  <div class="section-tag">Not your group?</div>
  <h2>The rest of the team</h2>
  <ul class="ag-next">
{neighbors(g)}
  </ul>
</section>"""


def staff_html():
    """Every role in one place: the group pages' rows, in full tables under one heading per group."""
    gs = [g for g in GROUPS if g.get("qualifications")]
    n = sum(len(g["qualifications"]) for g in gs)
    src = re.search(r'  <p class="ag-src">.*?</p>', info(next(g for g in gs if any("10862" in b for _, b in g["qualifications"])))).group(0)
    head = lambda g, pre: f'<h3 class="ag-h" id="{pre}-{g["key"]}"><a href="{g["slug"]}.html">{esc(g["label"])}</a></h3>'
    roles = "\n".join(head(g, "roles") + "\n" + table(["Role", "Requirements"], g["qualifications"]).replace("ag-table", "ag-table ag-role", 1) for g in gs)
    start = "\n".join(head(g, "start") + "\n" + table(["You are hiring", "Start with", "Before working alone"], [[f"{a}<small>{b}</small>", c, d] for a, b, c, d in g["onboarding"]]) for g in gs)
    moves = list(dict.fromkeys(tuple(r) for g in gs for r in g["new-role"]))
    return f"""<section class="section" id="qualifications">
  <div class="section-tag">Philippine requirements</div>
  <h2>Who can hold each role</h2>
  <p>{n} roles, in five groups. Each entry summarizes what the Department of Health (DOH) licensing rules and the Philippine Society of Nephrology (PSN) guidelines ask. Where the two differ, both are shown; the PSN guideline is usually the stricter. The role names open their study tracks.</p>
{roles}{RULES}
{src}
</section>

<section class="section" id="onboarding">
  <div class="section-tag">For unit leaders and preceptors</div>
  <h2>Onboarding a new hire</h2>
  <p>Give the new staff member the track on day one and agree on the order. The tables suggest where to start so the first modules match the first shifts. They do not replace your unit&rsquo;s orientation program or its competency sign-off. The trainer page in each track has printable checklists and a suggested schedule for the preceptor.</p>
{start}
</section>

<section class="section" id="new-role">
  <div class="section-tag">Career moves</div>
  <h2>Moving into a new role</h2>
  <p>Most people join the Academy at one track and move to another as their job changes. These are the common moves and the track that prepares for each.</p>
{table(["Moving from", "Moving to", "Study"], moves)}
</section>"""


def body(g):
    return staff_html() if g is STAFF else main_html(g)


def sub1(pat, rep, s, flags=re.S):
    out, n = re.subn(pat, lambda m: rep(m) if callable(rep) else rep, s, count=1, flags=flags)
    if n != 1:
        raise ValueError(f"build_groups: shell changed, pattern not found: {pat[:70]}")
    return out


def dates(old):
    now = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    pub = re.search(r'article:published_time" content="([^"]+)', old)
    mod = re.search(r'article:modified_time" content="([^"]+)', old)
    return (pub.group(1) if pub else now), (mod.group(1) if mod else now), now


def page(g, shell, old):
    slug, name = g["slug"], re.sub(r"<[^>]+>", "", g["h1"])
    url, title, desc = f"{SITE}/academy/{slug}", esc(g["title"]), html.escape(g["desc"])
    pub, mod, _ = dates(old)
    s = shell
    st = re.search(r"<title>(.*?)</title>", s).group(1)
    sd = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace(sd, desc).replace(st, title).replace(f"{SITE}/academy/{SHELL}", url)
    s = sub1(r'(<meta name="keywords" content=")[^"]*', lambda m: m[1] + g["kw"], s)
    card = ROOT / f"images/og/academy/{slug}.jpg"
    fp = hashlib.sha1(card.read_bytes()).hexdigest()[:10]
    s = re.sub(r"(content=\"" + re.escape(SITE) + r"/images/og/academy/)[^\"]+", lambda m: m[1] + f"{slug}.{fp}.jpg", s)
    s = re.sub(r'(article:published_time" content=")[^"]+', lambda m: m[1] + pub, s)
    s = re.sub(r'(article:modified_time" content=")[^"]+', lambda m: m[1] + mod, s)
    s = re.sub(r'("datePublished": ")[^"]+', lambda m: m[1] + pub[:10], s)
    s = re.sub(r'("dateModified": ")[^"]+', lambda m: m[1] + mod[:10], s)
    s = s.replace('"audienceType": "Registered nurses"', f'"audienceType": "{g["audience"]}"').replace('"name": "Nephrology nursing"', '"name": "Nephrology"')
    # hero
    s = sub1(r'(<div class="hero-tag">).*?</div>', lambda m: m[1] + "Renal Care Academy</div>", s)
    s = sub1(r"<h1>.*?</h1>", lambda m: f'<h1>{g["h1"]}</h1>', s)
    s = sub1(r'(<p class="hero-sub">).*?</p>', lambda m: m[1] + g["sub"] + "</p>", s)
    d = datetime.date.fromisoformat(pub[:10])
    s = sub1(r'(<span class="hero-published">.*?<time datetime=")[^"]+("[^>]*>)[^<]*', lambda m: m[1] + pub + m[2] + f"{d:%b} {d.day}, {d.year}", s)
    s = sub1(r"\n<span class=\"hero-refcount\">.*?</span></span>(?=\n<span><strong>Audience)", "", s) if re.search(r"hero-refcount", s) else s
    s = sub1(r"(<span><strong>Audience:</strong> )[^\n]*?</span>(?=\n)", lambda m: m[1] + g["audience"] + "</span>", s)
    s = sub1(r"\n<span class=\"hero-readtime\">.*?</time></span>", "", s)
    h = g["hero"]
    pic = (f'<picture>\n            <source srcset="../images/resp/{h}-800.webp 800w, ../images/{h}.webp 1536w" sizes="(max-width: 900px) 100vw, 860px" type="image/webp">\n'
           f'            <img src="../images/{h}.png" alt="{g["alt"]}" width="1536" height="1536" fetchpriority="high" loading="eager">\n          </picture>')
    s = sub1(r'<div class="hero-vignette[^>]*>\s*<picture>.*?</picture>', '<div class="hero-vignette">\n          ' + pic, s)
    # section bar and breadcrumb
    pills = [("tracks", "Tracks"), ("qualifications", "Who can hold each role"), ("onboarding", "Onboarding")]
    pills += [("new-role", "New role")] if g.get("new-role") else []
    pills += [("limits", "What it means"), ("groups", "Other groups")]
    if g is STAFF:
        pills = [("qualifications", "Requirements"), ("onboarding", "Onboarding"), ("new-role", "New role")]
    s = sub1(r'<div class="nav-pills">.*?</div>', '<div class="nav-pills">\n<a class="nav-pill cc-entry" href="/academy/custom-curriculum">Custom curriculum</a>\n'
             + "\n".join(f'<a class="nav-pill" href="#{i}">{t}</a>' for i, t in pills) + "\n</div>", s)
    s = sub1(r'<span class="nc-cur">.*?</span>', f'<span class="nc-cur">{name}</span>', s)
    s = sub1(r'<span class="nc-chip">5 tracks</span>', f'<span class="nc-chip">{sum(len(x.get("qualifications", [])) for x in GROUPS)} roles</span>' if g is STAFF else f'<span class="nc-chip">{len(g["tracks"])} tracks</span>', s)
    # body: the shell's card styles, this page's sections
    base = re.search(r'<main class="container">\s*(<style>.*?</style>)', s, re.S).group(1)
    s = sub1(r'(<main class="container">).*?</main>', lambda m: m[1] + "\n" + base + "\n" + CSS + "\n" + body(g) + "\n</main>", s)
    # tail: three sources, no list of every track
    refs = re.findall(r"<li>.*?</li>", re.search(r'<details class="ref-acc".*?</details>', s, re.S).group(0), re.S)
    keep = [r for r in refs if "2012-0001" in r or "psn.org.ph" in r]
    if "10862" in body(g):
        keep.append('<li>Republic Act No. 10862. (2016). <em>Nutrition and Dietetics Law of 2016</em>. <a href="https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/67177">https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/67177</a></li>')
    s = sub1(r'(<details class="ref-acc".*?<ol[^>]*>).*?</ol>', lambda m: m[1] + "\n" + "\n".join(keep) + "\n</ol>", s)
    s = s.replace(f"{len(refs)} sources</span>", f"{len(keep)} sources</span>", 1)
    s = sub1(r'(<div style="[^"]*">\s*<h4[^>]*>Abbreviations</h4>\s*<dl[^>]*>).*?</dl>', lambda m: m[1] + "".join(
        f'\n<dt style="font-weight:700;color:var(--text);">{a}</dt><dd style="margin:0;">{b}</dd>' for a, b in abbreviations(body(g))) + "\n</dl>", s)
    s = sub1(r"\n*<!-- RELATED-GUIDES-START -->.*?<!-- RELATED-GUIDES-END -->", "", s)
    s = s.replace("Educational self-study for registered nurses.", "Educational self-study for kidney care staff.")
    s = s.replace("custom-curriculum?track=nephrology-nursing", "custom-curriculum")
    from build_theme_dim import refresh_dimg
    from patch_vignette_trim import patch as trim
    path = ACADEMY / f"{slug}.html"
    return refresh_dimg(path, trim(s, path))


ABBR = {"ACLS": "Advanced cardiovascular life support.", "AKI": "Acute kidney injury.", "BLS": "Basic life support.", "CHD": "Center for Health Development, the regional office of the Department of Health.",
        "CKD": "Chronic kidney disease.", "CKRT": "Continuous kidney replacement therapy.", "CPD": "Continuing Professional Development.", "DOH": "Department of Health, Philippines.", "FDA": "Food and Drug Administration, Philippines.",
        "HD": "Hemodialysis.", "OT": "Occupational therapy.", "PCP": "Philippine College of Physicians.", "PD": "Peritoneal dialysis.", "PhilHealth": "Philippine Health Insurance Corporation.",
        "POD": "Physician-on-duty.", "PPE": "Personal protective equipment.", "PRC": "Professional Regulation Commission.", "PSN": "Philippine Society of Nephrology.", "PT": "Physical therapy.",
        "PNSP": "Pediatric Nephrology Society of the Philippines.", "PPS": "Philippine Pediatric Society.", "PRDR": "Philippine Renal Disease Registry.",
        "HDC": "Hemodialysis clinic.", "ICD": "International Classification of Diseases.", "RN": "Registered nurse.", "CV": "Curriculum vitae.", "QAPI": "Quality assessment and performance improvement.",
        "RO": "Reverse osmosis.", "TESDA": "Technical Education and Skills Development Authority."}


def abbreviations(body):
    text = re.sub(r"<[^>]+>", " ", body)
    return [(a, b) for a, b in sorted(ABBR.items(), key=lambda x: x[0].lower()) if re.search(rf"\b{a}\b", text)]


def nurses(s):
    """The umbrella page: same three sections, before 'What a certificate here means'."""
    g = next(x for x in GROUPS if x["slug"] == SHELL)
    s = re.sub(r"\n*" + re.escape(START) + r".*?" + re.escape(END) + r"\n*", "\n\n", s, flags=re.S)
    others = f'<section class="section" id="groups">\n  <div class="section-tag">Not a nurse?</div>\n  <h2>The rest of the team</h2>\n  <ul class="ag-next">\n{neighbors(g)}\n  </ul>\n</section>'
    s = s.replace('<section class="section" id="limits">', f"{START}\n{CSS}\n{info(g)}\n{others}\n{END}\n\n" + '<section class="section" id="limits">', 1)
    pills = '<a class="nav-pill" href="#qualifications">Requirements</a>\n<a class="nav-pill" href="#onboarding">Onboarding</a>\n'
    if 'href="#onboarding">Onboarding</a>' not in s:
        s = s.replace('<a class="nav-pill" href="#limits">', pills + '<a class="nav-pill" href="#limits">', 1)
    from build_theme_dim import refresh_dimg
    return refresh_dimg(ACADEMY / f"{SHELL}.html", s)


def main():
    check, stale = "--check" in sys.argv, []

    def put(path, text):
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(path.name)
            if not check:
                path.write_text(text, encoding="utf-8")

    p = ACADEMY / f"{SHELL}.html"
    shell = p.read_text(encoding="utf-8")
    put(p, nurses(shell))
    for g in WRITTEN + [STAFF]:
        path = ACADEMY / f'{g["slug"]}.html'
        put(path, page(g, shell, path.read_text(encoding="utf-8") if path.exists() else ""))
    print("Academy group pages:", ("stale " if check else "written ") + ", ".join(stale) if stale else "current")
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
