"""The illustrated map at the top of /my-kidney-journey/: two drawings of one road network (wide and tall) and the
places that stand on it. build.py calls journey_map(). Colors are in assets/my-kidney-journey.css (.kj-map), so the
map follows Daylight, Twilight and Night. Words for the places come from content.py.

A place is (wide x, wide y, tall x, tall y): the point where its picture stands, in the units of WIDE and TALL.
The road to steady kidneys is drawn widest on purpose: most people with CKD never need dialysis.
"""
WIDE, TALL = (1240, 530), (360, 950)

PLACES = {
    "creatinine": (100, 236, 92, 100), "ckd": (290, 334, 268, 100), "visit": (480, 236, 92, 275),
    "soon": (680, 334, 92, 450), "started": (905, 444, 268, 450), "transplant": (1120, 334, 268, 625),
    "caregiver": (130, 426, 92, 858), "hospital": (480, 440, 268, 858),
    "steady": (1080, 138, 268, 275), "care": (905, 254, 92, 625),
}

# id: (wide path, tall path)
ROADS = {
    "steady": ("M480 236C560 140 660 210 760 160S940 90 1080 138", "M92 264C150 256 210 256 268 264"),
    "ckd": ("M100 236C160 290 210 330 290 334", "M92 90C140 96 220 96 268 90"),
    "visit": ("M290 334C370 336 420 290 480 236", "M268 90C205 92 180 112 180 150S168 262 92 264"),
    "soon": ("M480 236C540 270 600 330 680 334", "M92 264C160 266 180 290 180 330S165 438 92 440"),
    "care": ("M680 334C760 330 830 290 905 254", "M92 440C160 442 177 465 177 505S165 613 92 615"),
    "transplant": ("M680 334C800 338 1000 328 1120 334", "M92 440C160 442 183 465 183 505S200 613 268 615"),
    "started": ("M680 334C720 400 800 448 905 444", "M92 440C150 446 210 446 268 440"),
    "swap": ("M905 444C1000 468 1070 440 1120 334", "M268 440C350 442 354 480 353 530S345 613 268 615"),
}
PATHS = {
    "along": ("M130 430C240 505 370 505 480 444", "M92 848C140 854 220 854 268 848"),
    "join": ("M480 444C565 425 590 340 556 286", "M92 848C10 846 6 800 6 740V320C6 280 30 266 60 265"),
    "join2": ("M130 430C50 390 110 330 160 288", ""),
}

# On the tall map the lit path from the hospital also runs past the caregiver, where the dotted one is already drawn.
LIT_TALL = {"join": "M268 848C220 854 140 854 " + PATHS["join"][1][1:]}

# For each starting point: the roads lit up, and what may come next as (place, words, link or None for a pathway).
CHECK = "/guides/slowing-ckd-progression"
CARE = "/handouts/conservative-kidney-care"
LIT = {
    "creatinine": ["ckd", "visit", "steady"], "ckd": ["visit", "steady", "soon"], "visit": ["steady", "soon"],
    "soon": ["care", "transplant", "started"], "started": ["swap"], "transplant": ["swap"],
    "caregiver": ["along"], "hospital": ["join"],
}
ALSO = {
    "creatinine": ("steady", "The cause is treated and your results recover", CHECK),
    "ckd": ("steady", "Your kidneys stay steady, with regular check-ups", CHECK),
    "visit": ("steady", "Your kidneys stay steady, with regular check-ups", CHECK),
    "soon": ("care", "You choose care without dialysis", CARE),
    "hospital": ("steady", "Your kidneys recover, and a blood test confirms it", CHECK),
}
LANDMARKS = {"steady": ("Steady kidneys, regular check-ups", CHECK), "care": ("Care without dialysis", CARE)}


def person(x, y, s=1, c="t", hair="h", extra=""):
    """A standing figure, feet at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="n" d="M-6 0v-15h5v15zM1 0v-15h5v15z"/>'
            f'<path class="{c}" d="M-9-14v-13q0-8 9-8t9 8v13z"/><circle class="s" cy="-42" r="7"/>'
            f'<path class="{hair}" d="M-7.4-42a7.4 7.6 0 0 1 14.8 0q-3-4-7.4-4t-7.4 4z"/>{extra}</g>')


def kidney(x, y, s, flip=False):
    """A kidney with the hilum on its inner side and the ureter leaving it. flip mirrors it for the other side."""
    return (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})"><path class="u" d="M5 1q5 3 5 21"/>'
            '<path class="k" d="M-1-15C8-16 11-8 8-3 5 0 5 2 8 5 10 11 6 16-1 15-11 14-13 5-12-1-11-9-8-14-1-15z"/></g>')


ART = {
    # a laboratory with a test tube on its sign
    "creatinine": '<path class="w" d="M12 92V44h72v48z"/><path class="r" d="M6 46 14 32h68l8 14z"/><path class="g" d="M20 56h16v14H20zM60 56h16v14H60z"/><path class="n" d="M40 92V62h16v30z"/><circle class="c" cx="48" cy="22" r="19"/><path class="a" d="M43 10h10v19a5 5 0 0 1-10 0z"/><path class="b" d="M43 20h10v9a5 5 0 0 1-10 0z"/><path class="l" d="M40 10h16"/>',
    # a notice board with a pair of kidneys
    "ckd": '<path class="d" d="M18 92V20h6v72zM72 92V20h6v72z"/><path class="r" d="M6 22 48 4l42 18z"/><path class="c" d="M12 24h72v46H12z"/>' + kidney(32, 43, 1.05) + kidney(64, 43, 1.05, True),
    # a clinic: doctor and visitor at the door
    "visit": '<path class="w" d="M10 92V38h76v54z"/><path class="t" d="M6 40V28h84v12z"/><path class="g" d="M16 48h18v14H16zM62 48h18v14H62z"/><path class="n" d="M39 92V54h18v38z"/><circle class="c" cx="48" cy="22" r="13"/><path class="t" d="M45 14h6v5h5v6h-5v5h-6v-5h-5v-6h5z"/>' + person(26, 94, .82, "c", "h", '<path class="l" d="M-4-33q0 9 4 10t4-10"/>') + person(70, 94, .82, "a2"),
    # a signpost where the road divides
    "soon": '<path class="d" d="M44 92V8h8v84z"/><path class="c" d="M50 14h28l10 9-10 9H50z"/><path class="t" d="M46 35H18L8 44l10 9h28z"/><path class="a2" d="M50 56h24l9 8-9 8H50z"/><path class="f" d="M30 92q4-14 10 0 6-12 9 0 7-12 11 0z"/>',
    # a dialysis chair beside its machine, under a roof
    "started": '<path class="w" d="M6 92V34h84v58z"/><path class="r" d="M0 36 48 8l48 28z"/><path class="t" d="M58 46h22v42H58z"/><path class="c" d="M61 50h16v11H61z"/><path class="l" d="M63 56h3l2-3 3 6 2-3h3"/><circle class="a" cx="69" cy="72" r="5"/><path class="q" d="M58 74q-8 2-13-4M58 79q-9 4-17-5"/><path class="n" d="M12 56q6-3 9 3l5 14h19v7H20zM18 80h5v9h-5zM39 80h5v9h-5z"/><circle class="s" cx="23" cy="51" r="6.5"/><path class="a2" d="M20 59h9l6 11h12v5H29z"/>',
    # two people and one kidney between them
    "transplant": person(24, 93, 1.25, "t") + person(72, 93, 1.25, "a2") + '<circle class="c" cx="48" cy="26" r="21"/>' + kidney(47, 24, .95) + '<path class="e" d="M33 62q15 9 30 0"/>',
    # two people arm in arm, one with a cane
    "caregiver": person(34, 93, 1.4, "t") + person(63, 93, 1.25, "a2", "o") + '<path class="e" d="M44 62q6 6 10 2"/><path class="l2" d="M80 93V62q0-5-5-5"/><path class="e" d="M71 62l5-4"/>',
    # home, lights on, with the hospital bag at the door
    "hospital": '<path class="w" d="M16 92V46h64v46z"/><path class="r" d="M6 50 48 14l42 36z"/><path class="g" d="M24 56h14v14H24z"/><path class="n" d="M50 92V58h18v34z"/><path class="c" d="M53 61h12v28H53z"/><path class="a2" d="M74 78h18v14H74z"/><path class="l" d="M79 78q0-6 4-6t4 6"/>',
    # a garden home and someone out walking
    "steady": '<path class="d" d="M80 92V54h5v38z"/><circle class="f" cx="82" cy="42" r="19"/><circle class="f" cx="70" cy="54" r="11"/><path class="w" d="M10 92V54h48v38z"/><path class="r" d="M2 58 34 28l32 30z"/><path class="g" d="M17 62h12v12H17z"/><path class="t" d="M38 92V64h13v28z"/>' + person(70, 94, .85, "a2"),
    # a bench under a tree
    "care": '<path class="d" d="M20 92V40h7v52z"/><circle class="f" cx="24" cy="30" r="23"/><circle class="f" cx="46" cy="40" r="15"/><circle class="s" cx="52" cy="54" r="6.5"/><circle class="s" cx="70" cy="54" r="6.5"/><path class="o" d="M45 54a7 7 0 0 1 14 0q-7-6-14 0z"/><path class="h" d="M63 54a7 7 0 0 1 14 0q-7-6-14 0z"/><path class="t" d="M44 80V69q0-8 8-8t8 8v11z"/><path class="a2" d="M62 80V69q0-8 8-8t8 8v11z"/><path class="d" d="M36 78h50v5H36zM41 83h4v9h-4zM77 83h4v9h-4z"/>',
}


def palm(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="trunk" d="M-3 0q3-24 1-46h4q3 24 3 46z"/>'
            '<path class="leaf" d="M0-46q-14-14-28 0 14-4 28 0zM0-46q14-14 28 0-14-4-28 0zM0-46q-20-2-24 16 9-12 24-16zM0-46q20-2 24 16-9-12-24-16zM0-46q-8-16-18-16 12 4 18 16zM0-46q8-16 18-16-12 4-18 16z"/></g>')


def cloud(x, y, s):
    return f'<path class="cloud" transform="translate({x} {y}) scale({s})" d="M-40 0q0-13 14-13 4-13 19-11 9-10 20 0 15-3 17 11 12 1 12 13z"/>'


def bush(x, y, s=1):
    return f'<path class="leaf" transform="translate({x} {y}) scale({s})" d="M-18 0q0-12 10-12 3-9 11-7 9-1 9 8 8 1 8 11z"/>'


def paddy(x, y, s=1):
    """Rice terraces: curved banks stepping down a slope."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path class="p1" d="M0 0q60-34 130-6l22 16q-80-26-160 10z"/><path class="p2" d="M-8 20q80-36 160-10l24 18q-96-28-196 12z"/>'
            '<path class="p1" d="M-20 40q100-40 196-12l22 18q-120-26-232 14z"/></g>')


def scene_wide():
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(60, 34, 1.6), (150, 70, 1.2), (236, 26, 1.8), (330, 58, 1.2), (418, 22, 1.4), (560, 40, 1.8), (640, 18, 1.2), (700, 66, 1.4), (820, 30, 1.6), (900, 58, 1.2), (1190, 26, 1.6)])
    return (f'<rect class="sky" width="1240" height="260"/><g class="stars">{stars}</g>'
            + cloud(180, 66, 1.1) + cloud(620, 58, .9) + cloud(842, 84, .7) +
            '<path class="far" d="M0 176q90-40 170-18Q250 150 300 92q14-14 28 0 54 58 150 66 100-34 190-10 120-40 230-14 90-50 342-26v200H0z"/>'
            '<path class="mid" d="M0 214q140-56 300-14 130-44 270-10 170-60 330-26 150-46 340-8v260H0z"/>'
            '<path class="near" d="M0 262q180-48 380-8 200-46 420-14 210-50 440-20v310H0z"/>'
            '<path class="front" d="M0 404q190-46 400-6 210 30 420-6 200-34 420 8v130H0z"/>'
            + paddy(620, 236, .72) + paddy(1010, 432, .9) + paddy(226, 212, .6)
            + palm(30, 300, .95) + palm(202, 262, .75) + palm(590, 402, .9) + palm(1216, 292, 1) + palm(778, 516, .95) + palm(24, 500, .9)
            + bush(388, 366) + bush(792, 306, .8) + bush(1010, 300, .9) + bush(612, 486, 1.1) + bush(1190, 494) + bush(238, 520, .9))


def scene_tall():
    return ('<rect class="sky" width="360" height="130"/><g class="stars"><circle cx="30" cy="16" r="1.3"/><circle cx="150" cy="24" r="1.4"/><circle cx="205" cy="12" r="1.2"/><circle cx="340" cy="20" r="1.4"/></g>'
            '<path class="far" d="M0 74q60-24 100-10 60 6 90-14 50-22 80 4 40-10 90 8v120H0z"/>'
            '<path class="mid" d="M0 112q90-34 190-8 90-24 170 2v180H0z"/><path class="near" d="M0 236q100-34 200-6 90 18 160-8v260H0z"/>'
            '<path class="mid" d="M0 420q110-30 210 0 80 20 150-8v260H0z"/><path class="near" d="M0 590q100-28 190-2 90 22 170-8v220H0z"/>'
            '<path class="front" d="M0 752q90-26 190-4 90 16 170-6v210H0z"/>'
            + palm(180, 246, .62) + palm(180, 600, .62) + palm(346, 752, .7) + palm(20, 756, .6) + bush(180, 420, .7) + bush(180, 948, .9))


def lines(i, cls):
    roads = "".join(f'<path data-road="{k}" class="road{" wide" if k == "steady" else ""}" d="{v[i]}"/>' for k, v in ROADS.items())
    under = roads.replace("data-road", "data-edge").replace('class="road', 'class="edge')
    lit = "".join(f'<path data-lit="{k}" class="lit{" foot" if k in PATHS else ""}" pathLength="1" d="{LIT_TALL.get(k, v[i]) if i else v[i]}"/>' for k, v in {**ROADS, **PATHS}.items() if v[i])
    foot = "".join(f'<path class="footpath" d="{v[i]}"/>' for v in PATHS.values() if v[i])
    size = (WIDE, TALL)[i]
    return (f'<svg class="kj-land {cls}" viewBox="0 0 {size[0]} {size[1]}" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            + (scene_wide, scene_tall)[i]() + foot + under + roads + lit + "</svg>")


def journey_map(P, GROUPS, base, uid, E, check):
    """Markup for the map. Without JavaScript each place is a plain link to its pathway."""
    def at(k):
        a, b, c, d = PLACES[k]
        return f"--x:{a / WIDE[0]:.2%};--y:{b / WIDE[1]:.2%};--tx:{c / TALL[0]:.2%};--ty:{d / TALL[1]:.2%}"

    pic = lambda k: f'<svg viewBox="0 0 96 96" aria-hidden="true" focusable="false">{ART[k]}</svg>'  # noqa: E731
    li = ""
    for _, keys in GROUPS:
        for k in keys:
            nxt = [(n, t, base + P[n]["slug"]) for n, t in P[k]["next"]]
            if k in ALSO:
                n, t, u = ALSO[k]
                nxt.insert(0 if n == "steady" else len(nxt), (n, t, check(u)))
            data = "|".join("~".join(x) for x in nxt)
            li += (f'<li style="{at(k)}"><a href="{base}{P[k]["slug"]}" data-key="{k}" data-line="{E(P[k]["line"])}" data-lights="{" ".join(LIT[k])}" data-next="{E(data)}" '
                   f'data-prep-ids="{" ".join(uid(i[0]) for i in P[k]["prepare"])}">{pic(k)}<b>{E(P[k]["say"])}</b></a></li>\n')
    marks = "".join(f'<li style="{at(k)}" class="kj-mark" data-mark="{k}"><a href="{check(u)}">{pic(k)}<b>{E(t)}</b></a></li>\n' for k, (t, u) in LANDMARKS.items())
    return f"""<nav class="kj-map" aria-labelledby="choose-h">
<div class="kj-ask"><h2 id="choose-h">What brings you here today?</h2><p>Choose the place that sounds like you. No one visits every stop, and most people with chronic kidney disease never need dialysis.</p></div>
<div class="kj-scene">{lines(0, "kj-w")}{lines(1, "kj-t")}
<i class="kj-sun" aria-hidden="true"></i><p class="kj-any" aria-hidden="true">At any point on the road</p>
<ul>
{li}{marks}</ul></div>
<div class="kj-here" data-here role="status" hidden></div>
</nav>"""
