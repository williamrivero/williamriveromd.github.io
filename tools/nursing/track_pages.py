"""The Nephrology Nursing umbrella page, and for each track built from this course (Core, Hemodialysis) a home page and a
timed final examination with its own certificate. Called by generate_nursing_course.py (N = that module)."""
import html
import re

OTHER = [   # tracks under the umbrella that have their own generators: slug, title, modules, who and what
    ("peritoneal-dialysis-nurse", "Peritoneal Dialysis Nursing", 12,
     "For nurses who train and follow patients who dialyze through the abdomen at home or on the ward."),
    ("transplant-nurse", "Kidney Transplant Nursing", 12,
     "For nurses who care for donors and recipients before, during, and after a kidney transplant."),
    ("pediatric-dialysis-nurse", "Pediatric Dialysis Nursing", 20,
     "For nurses who care for infants, children, and adolescents on hemodialysis or peritoneal dialysis."),
]
ROLES = [
    ("dialysis-charge-nurse", "Charge Nurse", 18, "Running one safe dialysis shift."),
    ("dialysis-head-nurse", "Head Nurse", 13, "Leading the unit, its staff, and its quality."),
    ("special-dialysis-nurse-roles", "Special Dialysis Nurse Roles", 14, "Portfolio work, such as access or education, beside chairside care."),
    ("transplant-coordinator", "Transplant Coordinator", 20, "Guiding donors and recipients from referral to follow-up."),
    ("dialysis-nurse-assistant", "Dialysis Nurse Assistant", 12, "Supporting patients and nurses within the assistant&rsquo;s role."),
]
TEXT = {
    "core": {
        "who": "For ward, clinic, and consult nurses, and for any nurse who is new to kidney care.",
        "sub": "Kidney assessment, chronic and acute kidney disease, treatment choices, transplantation, supportive care, and patient teaching, for nurses on the ward, in the clinic, and on the consult service.",
        "audience": "Registered nurses on wards, in clinics, and on consult services &middot; nurses new to kidney care",
        "h2": "The kidney patient outside the dialysis room",
        "lead": "Most people with kidney disease are never seen in a dialysis unit. They are on a medical ward, in a clinic, or at home with a swelling nobody has explained. This track prepares you for them: how to assess the kidney at the bedside, slow the disease, recognize sudden injury, prepare a patient for the next treatment, and stay useful when cure is no longer the goal.",
        "need": "You do not need dialysis experience. If you work in a hemodialysis unit, you may go straight to the Hemodialysis Nursing track; the two tracks do not repeat each other, and either one can be taken first.",
        "arc": [("Understand", "Modules 1 to 3", "Kidney function, chronic kidney disease, and diseases of the filter."),
                ("Treat and protect", "Modules 4 to 6", "Complications, nutrition, medicines, acute injury, and treatment choices."),
                ("Go with the patient", "Modules 7 to 10", "Home dialysis, transplantation, supportive care, and teaching.")],
        "alt": "Nephrology nurse checks a patient&rsquo;s ankle for swelling beside a hospital bed.",
        "kw": "nephrology nursing course, renal nurse training, CKD nursing, acute kidney injury nursing, kidney assessment nurse, nephrology nursing Philippines",
    },
    "hd": {
        "who": "For nurses who work, or are about to work, at the hemodialysis chair.",
        "sub": "From the first prescription check to the hardest emergencies: a complete study track for the nurse at the hemodialysis chair, with cases, a question bank in every module, a final examination, and a certificate of completion.",
        "audience": "Registered nurses in hemodialysis units &middot; preceptors, educators, and head nurses",
        "h2": "Everything the nurse at the chair is trusted with",
        "lead": "A hemodialysis nurse removes liters of fluid from a patient whose heart may already be struggling, through a needle that must not move, with a machine that must not be wrong. This track takes that responsibility one part at a time. It starts with the treatment itself, moves to the judgment that separates a safe nurse from a fast one, and ends with the unit as a whole.",
        "need": "You need a nursing license and an interest in dialysis. You do not need to finish the Core track first. When a lesson leans on general kidney knowledge, it links to the Core module that explains it.",
        "arc": [("Run a safe session", "Modules 1 to 4", "Prescription, vascular access, water and machine, and the complete session."),
                ("Think ahead of trouble", "Modules 5 to 9", "Fluid, bleeding, difficult access, medicines, and emergencies."),
                ("Care for the whole person", "Modules 10 to 12", "Nutrition and laboratory trends, special patients, and life on dialysis."),
                ("Work well in any unit", "Modules 13 and 14", "Reliever nursing, quality, and the capstone."),
                ("Go further", "Advanced Modules 1 and 2", "Continuous therapy and hemodiafiltration; incremental, expanded, and home hemodialysis.")],
        "alt": "Senior Filipino nurse educator explains an unconnected dialyzer to two newer nurses inside a bright hemodialysis unit.",
        "kw": "hemodialysis nurse training, dialysis nursing course, hemodialysis nurse certificate of completion, dialysis nurse competency, hemodialysis nursing Philippines, HD nurse study track",
    },
}
ABBR = {   # the questions are drawn at random, so the short forms are explained once, before the examination starts
    "core": "The questions use these short forms: chronic kidney disease (CKD), acute kidney injury (AKI), estimated glomerular filtration rate (eGFR), hemodialysis (HD), peritoneal dialysis (PD), continuous ambulatory peritoneal dialysis (CAPD), erythropoiesis-stimulating agent (ESA), and Kidney Disease: Improving Global Outcomes (KDIGO).",
    "hd": "The questions use these short forms: hemodialysis (HD), peritoneal dialysis (PD), acute kidney injury (AKI), erythropoiesis-stimulating agent (ESA), transferrin saturation (TSAT), parathyroid hormone (PTH), glycated hemoglobin (HbA1c), and hepatitis C virus (HCV).",
}
CSS = """<style>
.sch-card{display:none!important} /* the umbrella is not a track: each track page has its own save card */
.nt-words{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:14px 0 6px}
.nt-words div,.nt-arc li{border:1px solid var(--border);border-radius:14px;background:var(--white);padding:14px 16px}
.nt-words b,.nt-arc b{display:block;font-family:Inter,system-ui,sans-serif;font-size:1.02rem;margin-bottom:4px;color:var(--text)}
.nt-words span,.nt-arc span{display:block;font-size:14.5px;line-height:1.55;color:var(--text-mid)}
.nt-tracks,.nt-roles{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px;margin:14px 0 4px}
.nt-card{grid-column:span 2}.nt-card:nth-child(-n+2){grid-column:span 3}
.table-wrap table.nc-pm thead th.nc-pm-mod a{color:#fff!important}
@media print{.table-wrap table.nc-pm thead th.nc-pm-mod a{color:#1f3864!important}}
@media (min-width:1000px){.table-wrap table.nc-pm{table-layout:fixed;width:100%}.table-wrap table.nc-pm th.nc-pm-mod,.table-wrap table.nc-pm td.nc-pm-cell{min-width:0!important;padding-left:2px!important;padding-right:2px!important;text-align:center}.table-wrap table.nc-pm thead th:first-child{width:170px;min-width:0!important}.table-wrap table.nc-pm :is(th,td):last-child{width:150px;min-width:0!important;padding-right:8px!important}}
main .section :is(p,li,td) a:not([class]),main .alert a:not([class]){color:var(--teal)}
.nt-card{display:flex;flex-direction:column;border:1px solid var(--border);border-radius:14px;background:var(--white);overflow:hidden;text-decoration:none;color:var(--text)}
.nt-card:hover{border-color:var(--teal)}
.nt-card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}
.nt-card>span{display:flex;flex-direction:column;gap:6px;padding:14px 16px 16px;flex:1}
.nt-card b{font-family:Inter,system-ui,sans-serif;font-size:1.12rem;line-height:1.3}
.nt-card i{font-style:normal;font-size:14.5px;line-height:1.55;color:var(--text-mid)}
.nt-card small{margin-top:auto;padding-top:6px;font-size:13.5px;font-weight:700;color:var(--teal)}
.nt-arc{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:10px}
.nt-arc em{font-style:normal;font-size:13.5px;font-weight:700;color:var(--teal);display:block;margin-bottom:2px}
@media (max-width:900px){.nt-words{grid-template-columns:repeat(2,minmax(0,1fr))}.nt-card,.nt-card:nth-child(-n+2){grid-column:span 3}.nt-card:last-child:nth-child(odd){grid-column:1/-1}}
@media (max-width:620px){.nt-words{grid-template-columns:1fr}.nt-card,.nt-card:nth-child(-n+2){grid-column:1/-1}}
</style>
"""


def _img(N, stem):
    """The card picture of a track: its landscape tile, else a crop of its round hero, else nothing."""
    for f in (f"academy/landing/{stem}.webp", f"{stem}-card.webp", f"{stem}-vignette-hero.webp"):
        if (N.ROOT / "images" / f).exists():
            return f'<img src="../images/{f}" alt="" width="640" height="360" loading="lazy" decoding="async">'
    return ""


def _card(N, slug, title, text, foot):
    return f'  <a class="nt-card" href="{slug}.html">{_img(N, slug)}<span><b>{title}</b><i>{text}</i><small>{foot}</small></span></a>'


def _count(t):
    a = len(t["advanced"])
    return f'{len(t["mods"])} modules' + (f' and {a} advanced modules' if a else "")


def _case(title):
    """A case title for the syllabus table: no "Case C:" in front, first letter capital."""
    t = re.sub(r"^Case [A-Z]: *", "", title)
    return t[:1].upper() + t[1:]


def build_umbrella(N):
    T, fname = N.T, N.T.UMBRELLA["slug"] + ".html"
    order = ["doh2012", "psn2024"]
    foot = "final examination and certificate"
    tracks = [_card(N, t["slug"], t["title"], TEXT[k]["who"], f"{_count(t)}, {foot}") for k, t in T.TRACKS.items()]
    tracks += [_card(N, s, t, x, f"{n} modules, {foot}") for s, t, n, x in OTHER]
    roles = [_card(N, s, t, x, f"{n} modules, {foot}") for s, t, n, x in ROLES]
    hd, core = T.TRACKS["hd"], T.TRACKS["core"]
    main = CSS + f"""<section class="section" id="tracks">
  <div class="section-tag">Choose your track</div>
  <h2>Five tracks, each complete on its own</h2>
  <p>Kidney nursing is not one job. The nurse who cannulates a fistula, the nurse who teaches a family to do a bag exchange, and the nurse who watches a new transplant make urine need different knowledge. Each track below is written for one kind of work. Choose the one that matches where you work now. You can take another later, in any order.</p>
  <div class="nt-tracks">
{chr(10).join(tracks)}
  </div>
</section>

<section class="section" id="words">
  <div class="section-tag">How it works</div>
  <h2>Four words, and nothing else to learn first</h2>
  <div class="nt-words">
    <div><b>Track</b><span>One complete course of study for one kind of nursing work.</span></div>
    <div><b>Module</b><span>One lesson in a track. Modules are numbered from 1, and you study them in that order.</span></div>
    <div><b>Final examination</b><span>One timed test at the end of the track, drawn from all its modules.</span></div>
    <div><b>Certificate</b><span>Yours when every module quiz and the final examination are passed.</span></div>
  </div>
</section>

<section class="section" id="start">
  <div class="section-tag">Not sure?</div>
  <h2>Where to start</h2>
  <div class="table-wrap"><table>
  <thead><tr><th>Your work</th><th>Start with</th></tr></thead>
  <tbody>
  <tr><td>You are new to a hemodialysis unit, or already work in one</td><td><a href="{hd['slug']}.html">Hemodialysis Nursing</a></td></tr>
  <tr><td>You care for kidney patients on a ward, in a clinic, or on a consult service</td><td><a href="{core['slug']}.html">Nephrology Nursing Core</a></td></tr>
  <tr><td>You train or follow patients on peritoneal dialysis</td><td><a href="peritoneal-dialysis-nurse.html">Peritoneal Dialysis Nursing</a></td></tr>
  <tr><td>You work in a transplant ward or clinic</td><td><a href="transplant-nurse.html">Kidney Transplant Nursing</a></td></tr>
  <tr><td>Your patients are children</td><td><a href="pediatric-dialysis-nurse.html">Pediatric Dialysis Nursing</a></td></tr>
  <tr><td>You are a reliever, per diem, float, or returning dialysis nurse</td><td><a href="{N.MODS['18']['slug']}.html">Hemodialysis Nursing, {T.label('18')}</a>, then the rest of that track</td></tr>
  </tbody></table></div>
</section>

<section class="section" id="roles">
  <div class="section-tag">By role</div>
  <h2>When your job title changes</h2>
  <p>These tracks are about a responsibility, not a treatment. Most nurses take one after they are already competent at the bedside or chairside. The nurse assistant track is for assistants, who do not need a nursing license to study it.</p>
  <div class="nt-roles">
{chr(10).join(roles)}
  </div>
</section>

<section class="section" id="limits">
  <div class="section-tag">Please note</div>
  <h2>What a certificate here means</h2>
  <p>It shows that you studied the track and passed its tests. It is not a nursing license, not the certificate of training in renal dialysis nursing that Department of Health (DOH) licensing rules ask of a hemodialysis nurse, and not Continuing Professional Development (CPD) units.{N.cite('[[doh2012]][[psn2024]]', order)} Skill is shown on a real unit, under supervision, and signed off by a preceptor.</p>
</section>"""
    main = N.auto_expand(main, fname)
    nav = [("tracks", "Tracks"), ("words", "How it works"), ("start", "Where to start"), ("roles", "By role"), ("limits", "What it means")]
    pre = """<div class="container">
  <div class="nc-bar"><span class="nc-chip">5 tracks</span><span class="nc-chip">Free &middot; no account</span></div>
</div>"""
    desc = ("Nephrology Nursing at Renal Care Academy: five free, separate study tracks for nurses in kidney care. Core, hemodialysis, peritoneal dialysis, "
            "kidney transplant, and pediatric dialysis nursing, each with its own modules, final examination, and certificate of completion.")
    rel = [(hd["slug"] + ".html", "Track", hd["title"], TEXT["hd"]["who"]), (core["slug"] + ".html", "Track", core["title"], TEXT["core"]["who"]),
           (N.COURSE["educator_slug"] + ".html", "Educators", "Educator and Preceptor Resource", "Program structure, stations, and competency checklist.")]
    page = N.shell(fname, "Nephrology Nursing: Study Tracks for Nurses in Kidney Care", desc,
                   "nephrology nursing, hemodialysis nursing, peritoneal dialysis nursing, transplant nursing, pediatric dialysis nursing, renal nurse training Philippines",
                   "Nephrology Nursing", "Nephrology <em>Nursing</em>",
                   "One profession, several kinds of work. Choose the track that matches yours, study its modules in order, and finish with its own examination and certificate.",
                   "Registered nurses in kidney care &middot; head nurses, educators, and preceptors",
                   nav, pre, main, N.glossary_block(main, []), N.related_block(rel),
                   jsonld_extra={"@type": ["MedicalWebPage", "CollectionPage"], "description": desc},
                   hero_img={"file": _hero(N, "umbrella"), "alt": "Four nurses from different kidney care settings walk together along a hospital corridor."})
    (N.GUIDES / fname).write_text(page, encoding="utf-8")
    return fname, [N.REFS[k] for k in order]


def _hero(N, key):
    f = {"umbrella": "nephrology-nursing-umbrella-vignette-hero", "core": "nephrology-nursing-core-vignette-hero",
         "hd": "nephrology-nursing-vignette-hero"}[key]
    return f if (N.ROOT / "images" / f"{f}.webp").exists() else "nephrology-nursing-01-kidney-function-renal-assessment-vignette-hero"


def _bar(N, t, last=None):
    up = f'<a href="{N.T.UMBRELLA["slug"]}.html">{N.T.UMBRELLA["title"]}</a><span class="nc-sep">›</span>'
    me = f'<a href="{t["slug"]}.html">{t["title"]}</a><span class="nc-sep">›</span><span>{last}</span>' if last else f'<span>{t["title"]}</span>'
    return f'<div class="container">\n  <div class="nc-bar">{up}{me}</div>\n</div>'


def exam_numbers(t, n_mods):
    draw = t["exam_draw"]
    return draw, -(-draw * 8 // 10), draw // n_mods


def build_track_hub(N, key):
    T, t, x = N.T, N.T.TRACKS[key], TEXT[key]
    fname, edu, ids = t["slug"] + ".html", N.COURSE["educator_slug"] + ".html", T.seq(key)
    draw, mark, _ = exam_numbers(t, len(ids))
    order = ["doh2012", "psn2024", "ra9173", "anna7"] + (["hd2015", "va2019", "iso23500_3"] if key == "hd" else ["ckd2024", "ispd2022", "txcand2020"])
    cards, syl, xw = [], [], []
    for i in ids:
        m, x2 = N.MODS[i], N.MODS[i]["crosswalk"]
        adv = '<span class="nc-chip">Advanced</span>' if T.number(i)[1] else ""
        cards.append(N.tile(f'    <a class="nc-mod" href="{m["slug"]}.html" data-module="{i}">', f"""      <span class="nc-mod-top"><span>{T.label(i)}</span>{adv}</span>
      <span class="nc-mod-title">{m['plain']}</span>
      <span class="nc-mod-desc">{html.escape(html.unescape(m['sub']), quote=False)}</span>
      <span class="nc-mod-status" aria-live="off"></span>""", m["slug"]))
        no = ("A" if T.number(i)[1] else "") + str(T.number(i)[0])
        syl.append(f'<tr><td>{no}</td><td><a href="{m["slug"]}.html">{m["plain"]}</a></td><td>{_case(m["case"]["title"])}</td><td>About {N.read_minutes(i)} min</td></tr>')
        xw.append(f"<tr><td>{no}. {m['short']}</td><td>{x2['ph']}</td><td>{x2['anna']}</td><td>{x2['edtna']}</td><td>{x2['nncc']}</td></tr>")
    arc = "\n".join(f"    <li><em>{mods}</em><b>{b}</b><span>{d}</span></li>" for b, mods, d in x["arc"])
    adv_note = (" The two advanced modules come after Module 14 and are part of the certificate." if t["advanced"] else "")
    core_cites = ("the Kidney Disease Outcomes Quality Initiative (KDOQI) guidelines on hemodialysis adequacy and vascular access, and the ISO standard for dialysis fluid quality"
                  if key == "hd" else "Kidney Disease: Improving Global Outcomes (KDIGO) and the International Society for Peritoneal Dialysis (ISPD)")
    clinical = "[[hd2015]][[va2019]][[iso23500_3]]" if key == "hd" else "[[ckd2024]][[ispd2022]][[txcand2020]]"
    new_unit = "" if key != "hd" else f"""
  <div class="alert alert-teal" id="new-unit">
    <div class="alert-icon">🧭</div>
    <div class="alert-body">
      <h4>Starting in a unit you do not know?</h4>
      <p>If you are a reliever, per diem, float, agency, or returning nurse, read <a href="{N.MODS['18']['slug']}.html">{T.label('18')}, {N.MODS['18']['plain']}</a> before your first shift. It has a printable orientation checklist for the unit to fill in. Then study the track from Module 1.</p>
    </div>
  </div>"""
    main = CSS + f"""<section class="section" id="start">
  <div class="section-tag">Start here</div>
  <h2>{x['h2']}</h2>
  <p>{x['lead']}</p>
  <p>{x['need']}</p>
  <ol class="nt-arc">
{arc}
  </ol>{new_unit}
</section>

<section class="section" id="modules">
  <div class="section-tag">Modules</div>
  <h2>Study them in this order</h2>
  <p>Every module has the same parts: learning objectives, lessons with pictures and evidence, a fictional nursing case, a quiz with a reason under every option, prompts for supervised practice, and references.{adv_note}</p>
  <div class="nc-progress" id="nc-progress" hidden><span class="nc-progress-text"></span><button type="button" class="nc-btn nc-btn-ghost">Clear saved progress</button></div>
  <div class="nc-modgrid" id="nc-modules">
{chr(10).join(cards)}
  </div>
</section>

<section class="section" id="exam">
  <div class="section-tag">Examination and certificate</div>
  <h2>How you finish this track</h2>
  <ol class="nt-arc">
    <li><b>Pass every module quiz</b><span>All {len(ids)} of them, at 80 percent or better. You may retry as often as you like.</span></li>
    <li><b>Pass the final examination</b><span>{draw} questions drawn from all {len(ids)} modules, {draw} minutes, pass mark {mark} of {draw}.</span></li>
    <li><b>Print your certificate</b><span>It carries your name, &ldquo;{t['title']},&rdquo; the date, your score, and a code that an employer can check online.</span></li>
  </ol>
  <p style="margin-top:14px"><a class="nc-btn" style="text-decoration:none;display:inline-block" href="{t['slug']}-final-exam.html">Open the final examination</a></p>
  <p>The certificate records self-study. It is not a certificate of training in renal dialysis nursing under the Department of Health (DOH) licensing rules, and it carries no Continuing Professional Development (CPD) units. Skills such as cannulation, catheter care, and emergency response are learned on a real unit and signed off by a preceptor.{N.cite('[[doh2012]][[psn2024]]', order)}</p>
</section>

{N.progression_section(key)}<section class="section" id="syllabus">
  <div class="section-tag">Syllabus</div>
  <h2>The modules at a glance</h2>
  <p>Study time is an estimate for reading the lessons, working the case, and taking the quiz. It does not include supervised practice.</p>
  <div class="table-wrap"><table>
  <thead><tr><th>No.</th><th>Module</th><th>Nursing case</th><th>Self-study time</th></tr></thead>
  <tbody>
{chr(10).join(syl)}
  </tbody></table></div>
</section>

<section class="section" id="sources">
  <div class="section-tag">Curriculum sources</div>
  <h2>What the track is built on</h2>
  <p>Philippine sources define what is required locally: the Philippine Nursing Act, the DOH licensing order for dialysis facilities, and the Philippine Society of Nephrology (PSN) 2024 guidelines, which describe a structured nurse training program of three months or more.{N.cite('[[ra9173]][[doh2012]][[psn2024]]', order)} International curricula were used to check that nothing important was left out: the American Nephrology Nurses Association (ANNA) core curriculum,{N.cite('[[anna7]]', order)} the post-basic curriculum of the European Dialysis and Transplant Nurses Association/European Renal Care Association (EDTNA/ERCA), and the examination domains of the Nephrology Nursing Certification Commission (NNCC). Clinical statements rest on current guidelines, chiefly {core_cites}.{N.cite(clinical, order)} Each module lists its own references.</p>
  <div class="table-wrap"><table>
  <thead><tr><th>Module</th><th>Philippine source or expectation</th><th>ANNA core curriculum area</th><th>EDTNA/ERCA area</th><th>NNCC domain</th></tr></thead>
  <tbody>
{chr(10).join(xw)}
  </tbody></table></div>
  <p>The international columns map topics, not requirements; United States and European credentials do not apply to Philippine licensure.</p>
</section>

<section class="section" id="educators">
  <div class="section-tag">For educators and preceptors</div>
  <h2>Using the track in a training program</h2>
  <p>A head nurse or training provider can use this track as the guided-study part of a supervised program. The <a href="{edu}">educator and preceptor page</a> has a proposed structure, practical stations, and a printable competency checklist. They are proposals to adapt, not requirements of any regulator.</p>
</section>"""
    main = N.auto_expand(main, fname)
    nav = [("start", "Start here"), ("modules", "Modules"), ("exam", "Examination"), ("progression", "Competency map"), ("syllabus", "Syllabus"),
           ("sources", "Curriculum sources"), ("educators", "For educators")]
    other = T.TRACKS["core" if key == "hd" else "hd"]
    rel = [(T.UMBRELLA["slug"] + ".html", "All tracks", T.UMBRELLA["title"], "Every nursing track, and how to choose."),
           (other["slug"] + ".html", "Track", other["title"], TEXT["core" if key == "hd" else "hd"]["who"]),
           (edu, "Educators", "Educator and Preceptor Resource", "Program structure, stations, and competency checklist.")]
    desc = (f"{t['title']}: a free study track for registered nurses with {_count(t)}, each with cases and a question bank, "
            "a timed final examination, and a certificate of completion. " + html.unescape(x["who"]))
    page = N.shell(fname, f"{t['title']}: Study Track for Registered Nurses", desc, x["kw"], "Nephrology Nursing &middot; Track",
                   {"core": "Nephrology Nursing <em>Core</em>", "hd": "Hemodialysis <em>Nursing</em>"}[key], x["sub"], x["audience"], nav, _bar(N, t), main,
                   N.glossary_block(main, [("Preceptor", "An experienced nurse who supervises and assesses a learner in clinical practice.")]),
                   N.related_block(rel),
                   jsonld_extra={"@type": ["MedicalWebPage", "Course"], "description": desc,
                                 "provider": {"@type": "Organization", "name": "Renal Care Matters", "url": N.SITE + "/"},
                                 "educationalLevel": "Post-registration nursing", "numberOfCredits": 0,
                                 "hasPart": [{"@type": "LearningResource", "name": N.MODS[i]["title"], "url": f"{N.SITE}/guides/{N.MODS[i]['slug']}"} for i in ids]},
                   hero_img={"file": _hero(N, key), "alt": html.unescape(x["alt"])})
    (N.GUIDES / fname).write_text(page, encoding="utf-8")
    return fname, [N.REFS[k] for k in order]


def build_exam(N, key):
    T, t = N.T, N.T.TRACKS[key]
    fname, ids = t["slug"] + "-final-exam.html", T.seq(key)
    draw, mark, per = exam_numbers(t, len(ids))
    rows, qh, qi = [], [], 0
    for i in ids:
        m = N.MODS[i]
        no = ("A" if T.number(i)[1] else "") + str(T.number(i)[0])
        rows.append(f'<tr><td>{no}</td><td><a href="{m["slug"]}.html">{m["plain"]}</a></td><td>{len(m["quiz"])}</td></tr>')
        for q in m["quiz"]:
            qi += 1
            opts = []
            for oi, (text, correct, rat) in enumerate(q["options"]):
                oid = f"q{qi}{'abcd'[oi]}"
                back = f' <a href="{m["slug"]}.html">{T.label(i)}</a>.' if correct else ""
                opts.append(f"""    <div class="nc-opt">
      <div class="nc-opt-row"><input type="radio" name="q{qi}" id="{oid}" value="{'abcd'[oi]}" data-correct="{1 if correct else 0}" aria-describedby="{oid}-fb"><label for="{oid}">{text}</label></div>
      <div id="{oid}-fb"><span class="nc-verdict"></span><div class="nc-rat" hidden>{rat}{back}</div></div>
    </div>""")
            qh.append(f"""  <fieldset class="nc-q" data-q="{qi}" data-group="m{i}">
    <legend><span class="nc-qn">Question {qi}</span>{q['stem']}</legend>
{chr(10).join(opts)}
  </fieldset>""")
    words = {1: "one", 2: "two", 3: "three", 4: "four"}
    main = CSS + f"""<section class="section" id="about">
  <div class="section-tag">Before you begin</div>
  <h2>How this examination works</h2>
  <p>This is the final examination of the {t['title']} track. Each sitting draws <strong>{draw} questions at random</strong> from a bank of {qi}, {words[per]} from each module, with the answer choices shuffled. Choose the single best answer for each question, then select <strong>Check answers</strong>.</p>
  <div class="nt-words">
    <div><b>When</b><span>After you have finished every module and passed its quiz.</span></div>
    <div><b>Time</b><span>{draw} minutes, one for each question, in one sitting and without notes.</span></div>
    <div><b>Pass mark</b><span>{mark} of {draw} best answers (80 percent).</span></div>
    <div><b>If you fall short</b><span>Each explanation names its module. Read it again, then take a new set.</span></div>
  </div>
  <p>{ABBR[key]}</p>
  <p>A pass shows that you know the material. It does not show that you can do the work. Competence is shown on your own unit&rsquo;s equipment and signed off by a preceptor.</p>
  <div class="table-wrap"><table>
  <thead><tr><th>No.</th><th>Module</th><th>Questions in the bank</th></tr></thead>
  <tbody>
{chr(10).join(rows)}
<tr><td></td><td><strong>Total</strong></td><td><strong>{qi}</strong></td></tr>
  </tbody></table></div>
</section>

<section class="section" id="quiz">
  <div class="section-tag">Examination</div>
  <h2>{t['title']} final examination</h2>
  <form class="nc-quiz" id="nc-quiz" data-module="exam-{key}" data-draw="{draw}" data-stratify="1" data-pass="{mark}" novalidate>
{chr(10).join(qh)}
    <label class="nc-remember"><input type="checkbox" id="nc-remember"><span>Remember my result on this device (optional). Stored only in this browser; untick to erase it.</span></label>
    <div class="nc-actions">
      <button type="submit" class="nc-btn">Check answers</button>
      <button type="button" class="nc-btn nc-btn-ghost" data-nc-retry hidden>Try these again</button>
      <button type="button" class="nc-btn nc-btn-ghost" data-nc-newset>New set of questions</button>
    </div>
    <div class="nc-result" id="nc-result" role="status" aria-live="polite" tabindex="-1"></div>
  </form>
</section>"""
    main = N.auto_expand(main, fname)
    desc = (f"The timed final examination of the {t['title']} track at Renal Care Academy: {draw} questions drawn from a bank of {qi}, "
            "with a reason under every option and a certificate of completion for those who pass.")
    rel = [(t["slug"] + ".html", "Track home", t["title"], "Syllabus and all modules."),
           (T.UMBRELLA["slug"] + ".html", "All tracks", T.UMBRELLA["title"], "Every nursing track, and how to choose.")]
    page = N.shell(fname, f"{t['title']}: Final Examination", desc, TEXT[key]["kw"], f"{t['title']} &middot; Examination", "Final <em>Examination</em>",
                   f"{draw} questions in {draw} minutes, drawn from all {len(ids)} modules of the {t['title']} track. Pass it, and every module quiz, to earn your certificate.",
                   TEXT[key]["audience"], [("about", "Before you begin"), ("quiz", "Examination")], _bar(N, t, "Final examination"), main,
                   N.glossary_block(main, []), N.related_block(rel), hero_img={"file": _hero(N, key), "alt": html.unescape(TEXT[key]["alt"])})
    (N.GUIDES / fname).write_text(page, encoding="utf-8")
    return fname, []
