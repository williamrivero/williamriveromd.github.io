#!/usr/bin/env python3
"""Apply the Renal Care Academy taxonomy to every academy page (idempotent).

One source of truth for how the Academy is organized (set by Dr. Rivero, Nov 2026):

  Nephrology Nursing            Umbrella page (nephrology-nursing.html), split Dec 26 2026 into independent tracks:
                                Core, Hemodialysis, Peritoneal Dialysis, Kidney Transplant and Pediatric Dialysis Nursing
                                By Role: Head Nurse, Charge Nurse, Special Roles, Nurse Assistant
  Renal Care Physicians Track   Dialysis Clinical Head, Attending Nephrologist, Physician-on-Duty
  Renal Technicians Track       Dialysis Technician, Water Treatment Technician, Biomedical Equipment Technician
  Ancillary Staff Track         Renal Dietitian, Medical Records Officer/Custodian, Housekeeping & Support Staff
  Administrative Staff Track    Unit Operations Manager/Unit Manager, Billing & Claims Officer

For each page it sets: the hero tag ("<Group> Track · Module n of N"; a nursing track's own pages carry the track name), the breadcrumb
(Renal Care Academy › <Group> Track › <By ...> › <Track> › ...), the track name in <title>/og/twitter titles
and image alt text, and the course-home H1. Page slugs never change.

tools/academy/publish_academy.py runs this after every generator run, so a rebuild keeps the taxonomy.

    python3 tools/academy/apply_taxonomy.py [--dry-run]
"""
import re, sys, importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.academy import shared_tracks as ST
ACADEMY = ROOT / "academy"
DRY = "--dry-run" in sys.argv
_q = importlib.util.spec_from_file_location("acad_qual", Path(__file__).with_name("qualifications.py"))
Q = importlib.util.module_from_spec(_q); _q.loader.exec_module(Q)
QSTART, QEND = "<!-- ACAD-QUAL-START -->", "<!-- ACAD-QUAL-END -->"


def qual_box(slug):
    label, page = GROUPS[TRACKS[slug][0]]
    role, items = Q.QUAL[slug]
    lis = "".join(f"<li>{i}</li>" for i in items)
    return (f'{QSTART}\n<section class="section" id="qualifications">\n  <div class="section-tag">Philippine requirements</div>\n'
            f'  <h2>Who can hold this role</h2>\n  <div class="alert alert-teal"><div class="alert-icon">📋</div><div class="alert-body">'
            f'<h4>{role}: qualifications at a glance</h4><ul class="acad-qual">{lis}</ul>'
            f'<p class="q-note">{Q.SOURCES} The other roles in this group are on the <a href="{page}#qualifications">{label}</a> page.</p></div></div>\n'
            f'<style>.acad-qual{{margin:6px 0 8px;padding-left:20px;}}.acad-qual li{{margin:4px 0;}}.q-src{{display:inline-block;margin-left:4px;padding:0 6px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.03em;color:var(--teal);border:1px solid var(--border);}}.q-note{{font-size:12.5px;color:var(--text-muted);}}</style>\n</section>\n{QEND}\n')

GROUPS = {
    "nursing":        ("Nephrology Nursing", "nephrology-nursing.html"),
    "physicians":     ("Renal Care Physicians Track", "physicians.html"),
    "technicians":    ("Renal Technicians Track", "technicians.html"),
    "ancillary":      ("Ancillary Staff Track", "ancillary-staff.html"),
    "administrative": ("Administrative Staff Track", "administrative-staff.html"),
}
SUBS = {"role": ("By Role", "nephrology-nursing.html#roles")}      # "track" = an independent nursing track: no extra crumb

# slug: group, sub, name, H1, [old full names], [(old short, new short)]
TRACKS = {
    # the umbrella and its two generated tracks (generate_nursing_course.py writes their titles; None = leave as generated)
    "nephrology-nursing": ("nursing", "umbrella", "Nephrology Nursing", None, [], []),
    "nephrology-nursing-core": ("nursing", "track", "Nephrology Nursing Core", None, [], []),
    "hemodialysis-nursing": ("nursing", "track", "Hemodialysis Nursing", None, [], []),
    "peritoneal-dialysis-nurse": ("nursing", "track", "Peritoneal Dialysis Nursing", "Peritoneal Dialysis <em>Nursing</em>",
                                  ["Peritoneal Dialysis Nurse"], [("PD Nurse Module", "Peritoneal Dialysis Nursing Module")]),
    "pediatric-dialysis-nurse": ("nursing", "track", "Pediatric Dialysis Nursing", "Pediatric Dialysis <em>Nursing</em>",
                                 ["Pediatric Dialysis Nurse"], [("Pediatric Dialysis Nurse Module", "Pediatric Dialysis Nursing Module")]),
    "transplant-nurse": ("nursing", "track", "Kidney Transplant Nursing", "Kidney Transplant <em>Nursing</em>",
                         ["Kidney Transplant Nurse", "Transplant Nurse"],
                         [("Kidney Transplant Nurse Module", "Kidney Transplant Nursing Module"), ("Transplant Nurse Module", "Kidney Transplant Nursing Module")]),
    "dialysis-head-nurse": ("nursing", "role", "Head Nurse", "Head <em>Nurse</em>", ["Dialysis Head Nurse"], []),
    "special-dialysis-nurse-roles": ("nursing", "role", "Special Dialysis Nurse Roles", "Special Dialysis <em>Nurse Roles</em>", [], []),
    "dialysis-charge-nurse": ("nursing", "role", "Charge Nurse", "Charge <em>Nurse</em>", ["Dialysis Charge Nurse"], []),
    "dialysis-nurse-assistant": ("nursing", "role", "Dialysis Nurse Assistant / Patient Care Assistant (PCA)", "Dialysis Nurse Assistant / <em>PCA</em>", ["Dialysis Nurse Assistant / PCA"], []),
    "dialyzer-reprocessing-technician": ("technicians", None, "Dialyzer Reprocessing Technician", "Dialyzer Reprocessing <em>Technician</em>", [], []),
    "dialysis-clinical-head": ("physicians", None, "Dialysis Clinical Head", "Dialysis <em>Clinical Head</em>", [], []),
    "attending-nephrologist": ("physicians", None, "Attending Nephrologist", "Attending <em>Nephrologist</em>", [], []),
    "attending-pediatric-nephrologist": ("physicians", None, "Attending Pediatric Nephrologist", "Attending <em>Pediatric Nephrologist</em>", [], []),
    "nephrology-trainee": ("physicians", None, "Nephrology Fellow / Resident / Medical Intern", "Nephrology Fellow / Resident / <em>Medical Intern</em>", [], []),
    "vascular-surgeon": ("physicians", None, "Vascular Surgeon", "Vascular <em>Surgeon</em>", [], []),
    "physician-on-duty": ("physicians", None, "Physician-on-Duty", "Physician-on-<em>Duty</em>",
                          ["Physician on Duty in the Dialysis Unit"], [("Physician on Duty Module", "Physician-on-Duty Module")]),
    "hemodialysis-technician": ("technicians", None, "Dialysis Technician", "Dialysis <em>Technician</em>", [], []),
    "water-treatment-technician": ("technicians", None, "Water Treatment Technician", "Water Treatment <em>Technician</em>",
                                   ["Water Treatment System Technician"], []),
    "dialysis-biomedical-technician": ("technicians", None, "Biomedical Equipment Technician", "Biomedical Equipment <em>Technician</em>",
                                       ["Hemodialysis Center Biomedical Technician"], [("Dialysis Biomedical Technician Module", "Biomedical Equipment Technician Module")]),
    "renal-dietitian": ("ancillary", None, "Renal Dietitian", "Renal <em>Dietitian</em>", [], []),
    "medical-records-officer": ("ancillary", None, "Medical Records Officer/Custodian", "Medical Records <em>Officer/Custodian</em>",
                                ["Medical Records Officer and Custodian"], [("Records Officer Module", "Medical Records Officer Module")]),
    "social-worker": ("ancillary", None, "Renal Social Worker", "Renal Social <em>Worker</em>",
                      [], [("Renal Social Worker Module", "Renal Social Worker Module")]),
    "occupational-physical-therapist": ("ancillary", None, "Occupational and Physical Therapist", "Occupational and Physical <em>Therapist</em>",
                                        [], [("OT/PT Module", "Occupational and Physical Therapist Module")]),
    "dialysis-unit-support-staff": ("ancillary", None, "Housekeeping & Support Staff", "Housekeeping &amp; <em>Support Staff</em>",
                                    [], [("Dialysis Support Staff Module", "Housekeeping & Support Staff Module")]),
    "dialysis-unit-manager": ("administrative", None, "Unit Operations Manager/Unit Manager", "Unit Operations Manager/<em>Unit Manager</em>",
                              ["Dialysis Unit Operations Manager"], []),
    "philhealth-claims": ("administrative", None, "Billing & Claims Officer", "Billing &amp; <em>Claims Officer</em>",
                          ["PhilHealth Liaison/Claims Officer", "PhilHealth Liaison, Claims Officer and Clerk"],
                          [("PhilHealth Claims Module", "Billing & Claims Officer Module")]),
}
# hero-tag prefixes any generator may emit (old and new), longest first
OLD_TAGS = sorted([
    "Renal Care Academy &middot; Nephrology Nursing &middot; Specialty subtrack", "Renal Care Academy &middot; Transplant Nurse",
    "Nursing Education", "Nursing Specialty", "Nursing Leadership", "Physician Leadership", "Physician Practice", "Physician Education",
    "Renal Technician Program", "Dietitian Education", "Health Information", "Unit Operations", "Claims &amp; Coverage",
    "Nephrology Nursing &middot; Specialization", "Nephrology Nursing &middot; Role", "Renal Care Physicians", "Renal Technicians",
    "Ancillary Staff", "Administrative Staff", "Nephrology Nursing &middot; Support Staff",
    "Nephrology Nursing Track &middot; By Specialization", "Nephrology Nursing Track &middot; By Role",
    "Nephrology Nursing &middot; By Role", "Peritoneal Dialysis Nursing", "Pediatric Dialysis Nursing", "Kidney Transplant Nursing", "Renal Care Physicians Track",
    "Renal Technicians Track", "Ancillary Staff Track", "Administrative Staff Track"], key=len, reverse=True)


def track_of(name):
    if ST.module_id(name):
        return ST.track_slug(name)
    for slug in sorted(TRACKS, key=len, reverse=True):
        if name == slug + ".html" or name.startswith(slug + "-"):
            return slug
    return None


def tag_for(slug):
    g, sub = TRACKS[slug][0], TRACKS[slug][1]
    if sub == "track":
        return TRACKS[slug][2]
    return GROUPS[g][0] + (f" &middot; {SUBS[sub][0]}" if sub in SUBS else "")


def crumbs(slug):
    g, sub, name = TRACKS[slug][:3]
    out = ['<a href="./">Renal Care Academy</a>']
    if sub == "umbrella":
        return out, name
    target = GROUPS[g][1]
    out.append(f'<a class="nc-group" href="{target}">{GROUPS[g][0]}</a>')
    if sub in SUBS:
        out.append(f'<a class="nc-group" href="{SUBS[sub][1]}">{SUBS[sub][0]}</a>')
    return out, name


SEP = '<span class="nc-sep">›</span>'
CHAIN = re.compile(r'<a href="\./">Renal Care Academy</a>(?:\s*<span class="nc-sep">›</span>\s*<a (?:class="nc-group" )?href="[^"]*">[^<]*</a>)*(?:\s*<span class="nc-sep">›</span>\s*<span class="nc-cur">[^<]*</span>)?')


def apply(name, s):
    slug = track_of(name)
    if not slug:
        return s
    g, sub, new, h1, olds, shorts = TRACKS[slug]
    hub = name == slug + ".html"
    # hero tag
    def fix_tag(m):
        t = m.group(2)
        for a in OLD_TAGS:
            if t == a or t.startswith(a + " &middot; "):
                rest = t[len(a):]
                if sub == "track" and hub:      # course home of an independent nursing track
                    return m.group(1) + "Nephrology Nursing &middot; Track" + m.group(3)
                return m.group(1) + tag_for(slug) + rest + m.group(3)
        return m.group(0)
    s = re.sub(r'(<div class="hero-tag">)([^<]*)(</div>)', fix_tag, s, count=1)
    # breadcrumb
    bar = s.find('class="nc-bar"')
    if bar >= 0:
        m = CHAIN.search(s, bar)
        if m and m.start() - bar < 200:
            parts, nm = crumbs(slug)
            chain = SEP.join(parts) + SEP + (f'<span class="nc-cur">{nm}</span>' if hub else f'<a href="{slug}.html">{nm}</a>')
            rest = s[m.end():]
            if hub:   # drop the old "current page" crumb some generators emit right after the chain
                rest = re.sub(r'^\s*<span class="nc-sep">›</span>\s*<span>([^<]*)</span>',
                              lambda r: "" if r.group(1) in [nm] + olds + [o.replace("&amp;", "&") for o in olds] else r.group(0), rest, count=1)
            s = s[:m.start()] + chain + rest
    # track name in titles, social titles, image alt, JSON-LD names
    head, sep_, body = s.partition("</head>")
    for old in olds:
        rx = r'(?<![A-Za-z])(?<!The )' + re.escape(old) + r'(?=:| ·| &middot;|"|<| End| Trainer)'
        if old == "Transplant Nurse":
            rx = r'(?<!Kidney )' + rx
        head = re.sub(rx, new, head)
    for a, b in shorts:
        guard = f"(?<!{re.escape(b[:-len(a)])})" if b.endswith(a) and b != a else ""
        head = re.sub(guard + r'(?<![A-Za-z])' + re.escape(a), b, head)
    s = head + sep_ + body
    if hub:
        if h1:
            s = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', s, count=1, flags=re.S)
        s = re.sub(re.escape(QSTART) + r".*?" + re.escape(QEND) + r"\n?", "", s, flags=re.S)
        i = s.find('<section class="section"', s.find("<main"))
        i = s.find('<section class="section"', i + 10) if i > 0 else i   # after the opening section
        # Never land inside the placement pre-test block (apply_placement strips it, taking the box with it):
        # sit after <!-- PRETEST-END --> and any Emergency Readiness badge, as on a fully built page.
        if i > 0 and s.rfind("<!-- PRETEST-START -->", 0, i) > s.rfind("<!-- PRETEST-END -->", 0, i):
            j = s.find("<!-- PRETEST-END -->", i)
            if j > 0:
                i = j + len("<!-- PRETEST-END -->")
                i += 1 if s[i:i + 1] == "\n" else 0
                if s[i:].lstrip().startswith("<!-- RL-BADGE-START -->"):
                    k = s.find("<!-- RL-BADGE-END -->", i)
                    if k > 0:
                        i = k + len("<!-- RL-BADGE-END -->")
                        i += 1 if s[i:i + 1] == "\n" else 0
        if i > 0 and slug in Q.QUAL:
            s = s[:i] + qual_box(slug) + s[i:]
    return s


def main():
    changed = 0
    for p in sorted(ACADEMY.glob("*.html")):
        if p.name == "index.html":
            continue
        s = p.read_text(encoding="utf-8")
        t = apply(p.name, s)
        if t != s:
            changed += 1
            if not DRY:
                p.write_text(t, encoding="utf-8")
    print(("would update " if DRY else "taxonomy applied to ") + f"{changed} academy page(s)")


if __name__ == "__main__":
    main()
