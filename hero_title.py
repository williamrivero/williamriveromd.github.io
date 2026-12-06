"""Section landing-page titles (Nov 30 2026, Dr. Rivero: "the font is too small and minimally styled ... make it stand out
more, bespoke and tastefully designed"; "Only the landing pages get this treatment").

One shared treatment for the hero title of each section landing page (the pages in patch_hero_wash.TARGETS): a large,
heavy Inter title on one line where it fits, the accent word(s) in an <em> painted with the page's own color blend, and a
short gold-to-accent bar under it. Phones (<= 760 px) let the title wrap at a smaller size. patch_hero_wash.py writes the
CSS (<style id="hx-title-css">) and wraps the last word of a title that has no <em> yet. The physiology course home has
the same design written into its own builder (tools/physiology/build_course.py).

Per page: h1 selector, light accent blend, dark accent blend (None = the hero is dark in both themes), title color in
light / dark, whether the title stays on one line, and the size range.
"""

PAGES = {
    "clinical-reasoning/index.html": (".w-hero.rr-hero h1", "#071b42,#24647a 45%,#006e66", "#d6c8f5,#81d8c8 45%,#b5e4d8", "#1f3864", "#fff", False, "clamp(40px,5.2vw,64px)"),
    #  file                              h1 selector                 light blend                                    dark blend                              text light / dark       one line  size
    "guides/index.html":               (".hero h1",               "#f3d27a,#e8b44c 45%,#8fd3d8",                  None,                                     None, None,             False, "clamp(32px,4.2vw,52px)"),
    "guides/calculators.html":         ("body.calc-page .hero h1", "#3b1d8f,#6d3bd4 50%,#2563eb",                  "#c4b5fd,#a78bfa 50%,#93c5fd",            "#2a2358", "#fff",      True,  "clamp(40px,5vw,62px)"),
    "guides/nephrology-atlas-illustrations.html":(".atlas-header h1",        "#f3d27a,#f1c780 40%,#e9a8d8",                  None,                                     None, None,             True,  "clamp(34px,4.1vw,54px)"),
    "academy/index.html":              ("body .hero.acad-hero h1", "#7a5200,#b8860b 45%,#1a6b72",                  "#f3d27a,#e0a43a 45%,#7fd6c4",            "#123a36", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "academy/emergency-readiness.html":("body .hero.erh h1",       "#7f1d1d,#b91c1c 45%,#c2410c",                  "#fca5a5,#f87171 45%,#fdba74",            "#1f2a44", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "paratus/index.html":              ("body .hero.erh h1",       "#7f1d1d,#b91c1c 45%,#c2410c",                  "#fca5a5,#f87171 45%,#fdba74",            "#1f2a44", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "paratus/emergency-readiness.html":("body .hero.erh h1",       "#7f1d1d,#b91c1c 45%,#c2410c",                  "#fca5a5,#f87171 45%,#fdba74",            "#1f2a44", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "watch/index.html":                (".w-hero.vi-anim h1",      "#0e4a50,#1a6b72 40%,#4338ca",                  "#7fd6c4,#8fd3d8 45%,#a5b4fc",            "#1f3864", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "drugs/index.html":                ("body.dd-index-page section.hero h1", "#831843,#9d174d 45%,#c2410c",       "#f9a8d4,#f472b6 45%,#fdba74",            "#5c0f30", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "journal-club/index.html":         (".w-hero.jc-anim h1",      "#3b1d6e,#4B3280 45%,#1A6B72",                  "#d6c8f5,#b9a3e3 45%,#7fd6c4",            "#1f3864", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "downloads/index.html":            (".w-hero.ho-anim h1",      "#6b4a00,#92710a 45%,#b45309",                  "#f3d27a,#e0a43a 45%,#fdba74",            "#3a2a06", "#fff",      True,  "clamp(40px,5.2vw,64px)"),   # Handouts (Dec 1 2026)
    "updates.html":                    (".w-hero h1",              "#7a5200,#b8860b 40%,#1a6b72",                  "#f3d27a,#e0a43a 45%,#7fd6c4",            "#1f3864", "#fff",      True,  "clamp(40px,5.2vw,64px)"),
    "kidney-care/index.html":     (".w-hero.lc-hero h1",      "#0e4a50,#1a6b72 45%,#2e6b3e",                  "#7fd6c4,#8fd3d8 45%,#a8dcb4",            "#1f3864", "#fff",      True,  "clamp(40px,5.2vw,64px)"),   # Find Kidney Care (Dec 2 2026)
}

DARK = 'html[data-theme~="dark"]'


def css(rel):
    if rel not in PAGES:
        return ""
    h1, light, dark, tl, td, one, size = PAGES[rel]
    em = f"{h1} em"
    out = [
        "/* hx-title: landing-page title (hero_title.py, Nov 30 2026) */",
        f"{h1}{{font:800 {size}/1.04 Inter,system-ui,sans-serif!important;letter-spacing:-.035em!important;"
        f"{'white-space:nowrap;' if one else 'text-wrap:balance;'}max-width:none!important{';color:' + tl + '!important' if tl else ''}}}",
        f"{h1} br{{display:none}}" if one else "",
        f"{em}{{font-style:normal!important;font-weight:800;padding-bottom:.06em;"
        f"background:linear-gradient(100deg,{light});-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent}}",
        f"{h1}::after{{content:\"\";display:block;width:clamp(64px,7vw,96px);height:6px;margin-top:.24em;border-radius:6px;"
        f"background:linear-gradient(90deg,#c9a227,#e0a43a 40%,{light.split(',')[-1].split()[0]})}}",
        f"@media (max-width:760px){{{h1}{{white-space:normal;font-size:clamp(32px,9.5vw,44px)!important;text-wrap:balance}}}}",
        f"@media print{{{em}{{-webkit-text-fill-color:currentColor;background:none!important}}{h1}::after{{display:none}}}}",
    ]
    if rel == "guides/index.html":   # long title + tagline: the tagline stays a second, smaller line
        out.append(f"{h1} br{{display:none}}{em}{{display:block;font-size:.5em;font-weight:700;letter-spacing:-.01em;margin-top:.3em}}")
        # the main title carries its own soft blend (Nov 30 2026, Dr. Rivero: "Title needs css gradient styling")
        out.append(f"{h1} .hx-main{{padding-bottom:.06em;background:linear-gradient(100deg,#ffffff,#fde4c4 45%,#f3c98a 75%,#a8e0e3);"
                   f"-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}"
                   f"@media print{{{h1} .hx-main{{-webkit-text-fill-color:currentColor;background:none}}}}")
    if dark:
        out.append(f"{DARK} {em}{{background-image:linear-gradient(100deg,{dark});-webkit-background-clip:text;background-clip:text}}")
        if td:
            out.append(f"{DARK} {h1}{{color:{td}!important}}")
    return "".join(x for x in out if x)
