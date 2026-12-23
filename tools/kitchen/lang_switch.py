"""English | Tagalog switch on every Kidney Kitchen page (Dec 20 2026, William).

Run LAST in the Kitchen order, after seo_kitchen.py (which writes tl/kidney-kitchen/):
  build_kitchen.py -> build_lessons.py -> build_sample_week.py -> reference_nutrition.cjs
  -> seo_kitchen.py -> tl_build.py -> tl_pages.py -> lang_switch.py -> patch_theme_modes.py
Idempotent (KK-LANG markers). `--check` exits 1 if any page is missing or has a stale switch.

Design = the site's existing page-pair switch (.food-language on the food pages, .tl-lang on /tl/ guides):
two pills, "English" and "Tagalog", current page filled. Inserted right under the breadcrumb in the hero.
  - English page WITH a Tagalog page: Tagalog pill links to it.
  - English page WITHOUT one: Tagalog pill is shown muted, not a link, with "malapit na" (coming soon),
    so nobody lands on the 5-recipe hub thinking that is all there is.
  - Landing: Tagalog pill goes to the Tagalog hub and says how many recipes are translated.
  - Tagalog pages: English pill links back; the old "Read in English" line is removed (the switch replaces it).
The old "Mga resipe sa Tagalog" link beside the recipe count (KK-TL-HUB, from seo_kitchen.py) is removed.
Pages in both languages carry the ids #glb-en / #glb-tl and class "active" on the pills: patch_lang_float.py (run after
this script) then adds the site's floating ENG / TAG button, so the switch is also reachable far down the page
(phones: under "This page"). On phones the pills sit at the right, clear of the fixed profile tab on the left edge.
Styles are inlined once per page (<style id="kk-lang-css">) for Light, Dim, Dark and E-paper.
"""
import glob, os, re, sys

CSS = ('<style id="kk-lang-css">'
       '.kk-lang{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:2px 0 12px;font-size:.88rem;font-weight:700}'
       '.kk-lang>a,.kk-lang>span{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:4px 15px;border:1px solid rgba(14,74,80,.32);'
       'border-radius:999px;background:rgba(255,255,255,.55);color:#0e4a50;text-decoration:none;line-height:1.2}'
       '.kk-lang>a:hover{background:rgba(255,255,255,.9)}'
       '.kk-lang>a:focus-visible{outline:2px solid #a06b00;outline-offset:2px}'
       '.kk-lang>[aria-current=page]{background:#165d63;border-color:#165d63;color:#fff}'
       '.kk-lang>.kk-lang-soon{border-style:dashed;background:transparent;color:#4a5f63;cursor:default}'
       '.kk-lang small{font-size:.74rem;font-weight:600;opacity:.85}'
       'html[data-theme=dark] .kk-lang>a,html[data-theme=dark] .kk-lang>span{border-color:rgba(233,245,244,.35);background:rgba(255,255,255,.06);color:#eaf6f4}'
       'html[data-theme=dark] .kk-lang>a:hover{background:rgba(255,255,255,.14)}'
       'html[data-theme=dark] .kk-lang>[aria-current=page]{background:#e2b95f;border-color:#e2b95f;color:#0f1520}'
       'html[data-theme=dark] .kk-lang>.kk-lang-soon{background:transparent;color:#b9c8cc}'
       'html[data-theme=dark][data-shade=dim] .kk-lang>[aria-current=page]{background:#d9b25c;border-color:#d9b25c;color:#141a22}'
       'html[data-shade=epaper] .kk-lang>a,html[data-shade=epaper] .kk-lang>span{border-color:#111;background:#fff;color:#111}'
       'html[data-shade=epaper] .kk-lang>[aria-current=page]{background:#111;border-color:#111;color:#fff}'
       'html[data-shade=epaper] .kk-lang>.kk-lang-soon{color:#444}'
       '@media (max-width:640px){.kk-lang{justify-content:flex-end}.kk-lang>a,.kk-lang>span{min-height:44px;padding:6px 18px}'
       '.rcm-dock-item .rcm-lf .rcm-lf-menu{right:auto;left:0;transform-origin:bottom left}}'  # float is first in the "This page" panel: open inward
       '@media print{.kk-lang{display:none!important}}'
       '</style>')

SOON_TITLE = 'Wala pang Tagalog na bersyon ang pahinang ito. Isinasalin pa.'
GROUP = '<div class="kk-lang" role="group" aria-label="Language / Wika">'


def en_url(name):
    return '/kidney-kitchen/' if name == 'index' else f'/kidney-kitchen/{name}'


def tl_url(name):
    return '/tl/kidney-kitchen/' if name == 'index' else f'/tl/kidney-kitchen/{name}'


def switch_en(name, tl_names, n_tl, n_all):
    ids = (' id="glb-en" class="active"', ' id="glb-tl"') if name in tl_names else ('', '')
    en = f'<a{ids[0]} href="{en_url(name)}" lang="en" hreflang="en" aria-current="page">English</a>'
    if name == 'index':
        tl = f'<a{ids[1]} href="{tl_url(name)}" lang="tl" hreflang="tl">Tagalog <small>{n_tl} sa {n_all} resipe</small></a>'
    elif name in tl_names:
        tl = f'<a{ids[1]} href="{tl_url(name)}" lang="tl" hreflang="tl">Tagalog</a>'
    else:
        tl = f'<span class="kk-lang-soon" lang="tl" aria-disabled="true" title="{SOON_TITLE}">Tagalog <small>malapit na</small></span>'
    return '<!-- KK-LANG -->' + GROUP + en + tl + '</div><!-- /KK-LANG -->'


def switch_tl(name):
    return ('<!-- KK-LANG -->' + GROUP + f'<a id="glb-en" href="{en_url(name)}" lang="en" hreflang="en">English</a>'
            f'<a id="glb-tl" class="active" href="{tl_url(name)}" lang="tl" hreflang="tl" aria-current="page">Tagalog</a></div><!-- /KK-LANG -->')


def apply(t, sw, is_tl):
    t = re.sub(r'<!-- KK-LANG -->.*?<!-- /KK-LANG -->', '', t, flags=re.S)
    t = re.sub(r'<style id="kk-lang-css">.*?</style>\n?', '', t, flags=re.S)
    t = re.sub(r'<!-- KK-TL-HUB -->.*?<!-- /KK-TL-HUB -->', '', t, flags=re.S)
    if is_tl:  # the switch replaces the single "Read in English" / "All N recipes in English" line in the hero
        t = re.sub(r'<p class="kk-small" style="margin-top:10px"><a href="/kidney-kitchen/[^"]*" hreflang="en" lang="en">(?:Read in English|All \d+ recipes in English)[^<]*</a></p>', '', t, count=1)
    hero = re.search(r'<section class="hero[^"]*">.*?</section>', t, flags=re.S)
    if not hero:
        return None
    h = hero.group(0)
    if '</nav>' in h.split('<h1', 1)[0]:
        h2 = h.replace('</nav>', '</nav>' + sw, 1)
    else:
        h2 = h.replace('<div class="hero-copy">', '<div class="hero-copy">' + sw, 1)
    t = t.replace(h, h2, 1)
    t = t.replace('</head>', CSS + '\n</head>', 1)
    return t


SITE = 'https://renalcarematters.com'


def add_hreflang(t, name):
    en, tl = SITE + en_url(name), SITE + tl_url(name)
    blk = (f'<!-- KK-HREFLANG --><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="tl" href="{tl}">'
           f'<link rel="alternate" hreflang="x-default" href="{en}"><!-- /KK-HREFLANG -->\n')
    return t.replace('<link rel="canonical"', blk + '<link rel="canonical"', 1) if '<link rel="canonical"' in t else t


def main():
    check = '--check' in sys.argv
    en_pages = sorted(glob.glob('kidney-kitchen/*.html'))
    tl_pages = sorted(glob.glob('tl/kidney-kitchen/*.html'))
    tl_names = {os.path.basename(p)[:-5] for p in tl_pages}
    recipes = {os.path.basename(p)[:-5] for p in glob.glob('tools/kitchen/recipes/*.json')}
    n_tl = len(tl_names & recipes)
    n_all = len(glob.glob('tools/kitchen/recipes/*.json')) or len(en_pages)
    stale, missing = [], []
    for p in en_pages + tl_pages:
        name = os.path.basename(p)[:-5]
        is_tl = p.startswith('tl/')
        t = open(p, encoding='utf-8').read()
        sw = switch_tl(name) if is_tl else switch_en(name, tl_names, n_tl, n_all)
        new = apply(t, sw, is_tl)
        if new is not None and not is_tl and name in tl_names and '<!-- KK-HREFLANG -->' not in new:
            new = add_hreflang(new, name)  # pages seo_kitchen.py does not cover (Learn, Dairy, sample week, ...)
        if new is None:
            missing.append(p)
            continue
        if new != t:
            stale.append(p)
            if not check:
                open(p, 'w', encoding='utf-8').write(new)
    if missing:
        print('no hero (skipped):', ', '.join(missing))
    print(f'{"stale" if check else "updated"}: {len(stale)} of {len(en_pages) + len(tl_pages)} pages; Tagalog recipes: {n_tl} of {n_all}')
    if check and stale:
        sys.exit(1)


if __name__ == '__main__':
    main()
