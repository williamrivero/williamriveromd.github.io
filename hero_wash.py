"""Shared moving color wash for the animated section heroes (Nov 30 2026).

Dr. Rivero: "the website, though, feels sluggish". The section heroes (guides index, calculators, Atlas, Academy,
Emergency Readiness, Videos, Drug Index, physiology course) animated `background-position` on a 240% gradient. That is a
main-thread animation: every frame the browser recalculated styles for the whole document and repainted the hero (on the
guides index, ~800 ms of style work every 3 s while idle, on a mid-range phone).

The wash is now a real element, the hero's first child, 240% of the hero's size, that inherits the hero's own background
(so light / dark / Dim follow the hero's rules) and slides with `transform`, which the graphics chip animates without
touching the page. Same path as before (background-position 0% 0% -> 85% 40% -> 100% 100%).

Use: put WASH_DIV as the first child of the hero, add CSS once to the page, and give the hero
`animation:none; isolation:isolate` (HERO_RULES(selector)). Hand-built pages carry the same markup and CSS.
"""

WASH_DIV = '<div class="hx-wash" aria-hidden="true"></div>'

CSS = (
    "/* hx-wash: moving color wash on the compositor (hero_wash.py, Nov 30 2026) */"
    ".hx-wash{position:absolute;left:0;top:0;width:240%;height:240%;background:inherit;"
    "background-size:100% 100%!important;background-position:0 0!important;background-attachment:scroll!important;"
    "z-index:-1;pointer-events:none;will-change:transform;animation:hx-wash 26s ease-in-out infinite alternate}"
    "@keyframes hx-wash{0%{transform:translate3d(0,0,0)}50%{transform:translate3d(-49.6%,-23.3%,0)}"
    "100%{transform:translate3d(-58.3%,-58.3%,0)}}"
    "@media (prefers-reduced-motion:reduce){.hx-wash{animation:none}}"
    "html[data-shade=epaper] .hx-wash{animation:none}"
    "@media print{.hx-wash{display:none}}"
)


def hero_rules(selector):
    """The hero keeps its gradient as a static fallback; its own animation stops."""
    return f"{selector}{{animation:none!important;isolation:isolate}}"
