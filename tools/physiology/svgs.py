# Original inline SVG diagrams for the Normal Kidney Physiology course (schematic, not to scale).
# Colors are always paired with a line style and a text label, so meaning never rests on color alone.

DUALROUTE = '''<figure class="kp-fig" id="fig-dual-route">
<div class="kp-figk">Figure · schematic, not to scale</div>
<svg viewBox="0 0 900 400" role="img" aria-labelledby="fdr-t fdr-d">
<title id="fdr-t">Two paths through a nephron: the blood path and the filtrate path</title>
<desc id="fdr-d">Blood enters through the afferent arteriole, passes the glomerulus, leaves through the efferent arteriole and flows through the capillaries around the tubule before reaching the renal vein. Filtrate starts in Bowman space, runs through the proximal tubule, loop of Henle, distal tubule and collecting duct, and leaves as urine. Arrows show water and solutes returning from the tubule to the capillaries.</desc>
<defs>
<marker id="ar-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c0392b"/></marker>
<marker id="ar-f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c9a227"/></marker>
<marker id="ar-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1a6b72"/></marker>
</defs>
<!-- blood path -->
<path class="kp-svg-blood" d="M20,70 H120 C150,70 150,120 175,130" fill="none" stroke-width="7" stroke-linecap="round" marker-end="url(#ar-b)"/>
<circle cx="200" cy="150" r="36" fill="none" class="kp-svg-blood" stroke-width="4"/>
<path class="kp-svg-blood" d="M190,140 q10,-14 20,0 q10,14 20,0 M182,158 q12,-12 24,0 q12,12 24,0" fill="none" stroke-width="3"/>
<path class="kp-svg-blood" d="M226,130 C250,110 260,70 300,70 H860" fill="none" stroke-width="6" stroke-linecap="round" marker-end="url(#ar-b)"/>
<text x="20" y="56" class="kp-svg-t">Afferent arteriole</text>
<text x="258" y="56" class="kp-svg-t">Efferent arteriole → capillaries around the tubule</text>
<text x="760" y="56" class="kp-svg-t">Renal vein</text>
<!-- Bowman capsule + tubule -->
<path d="M160,150 a40,40 0 1,0 80,0" fill="none" stroke="var(--text-muted)" stroke-width="3"/>
<text x="150" y="212" class="kp-svg-s">Bowman space</text>
<path class="kp-svg-filt" d="M240,165 C270,175 290,195 330,195 H430 V350 H500 V215 H600 C640,215 650,250 690,250 H740 V380" fill="none" stroke-width="6" stroke-dasharray="11 7" stroke-linecap="round" marker-end="url(#ar-f)"/>
<text x="300" y="186" class="kp-svg-t">Proximal tubule</text>
<text x="360" y="372" class="kp-svg-t">Loop of Henle</text>
<text x="520" y="206" class="kp-svg-t">Distal tubule</text>
<text x="752" y="300" class="kp-svg-t">Collecting duct</text>
<text x="752" y="318" class="kp-svg-s">→ urine</text>
<!-- return arrows -->
<g class="kp-svg-back" stroke-width="3" fill="none" marker-end="url(#ar-t)">
<path d="M345,182 V92"/><path d="M395,182 V92"/><path d="M462,240 C462,180 470,120 470,92"/><path d="M560,202 V92"/><path d="M700,238 V92"/>
</g>
<text x="590" y="150" class="kp-svg-s">Water and solutes return to the blood</text>
<!-- legend -->
<g transform="translate(20,290)">
<line x1="0" y1="0" x2="34" y2="0" class="kp-svg-blood" stroke-width="6"/><text x="42" y="4" class="kp-svg-s">Blood (solid red)</text>
<line x1="0" y1="24" x2="34" y2="24" class="kp-svg-filt" stroke-width="6" stroke-dasharray="9 6"/><text x="42" y="28" class="kp-svg-s">Filtrate (dashed gold)</text>
<line x1="0" y1="48" x2="34" y2="48" class="kp-svg-back" stroke-width="3"/><text x="42" y="52" class="kp-svg-s">Returned to blood (thin teal arrows)</text>
</g>
</svg>
<figcaption><p class="fig-desc">Blood passes two capillary beds in a row: the glomerulus, which filters, then the capillaries around the tubule, which take fluid back. The filtrate runs from Bowman space to the collecting duct; what is not returned becomes urine.</p></figcaption>
</figure>'''

FOURPROC = '''<figure class="kp-fig" id="fig-four-processes">
<div class="kp-figk">Figure · schematic, not to scale</div>
<svg viewBox="0 0 900 330" role="img" aria-labelledby="ffp-t ffp-d">
<title id="ffp-t">The four processes: filtration, reabsorption, secretion and excretion</title>
<desc id="ffp-d">A glomerulus on the left filters fluid into the tubule (1, filtration). Along the tubule, arrows go up from the tubule to the capillary (2, reabsorption) and down from the capillary into the tubule (3, secretion). Fluid leaving the end of the tubule is excreted (4, excretion).</desc>
<defs>
<marker id="ar4g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c9a227"/></marker><marker id="ar4t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1a6b72"/></marker><marker id="ar4v" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6d28d9"/></marker>
</defs>
<!-- capillary -->
<rect x="200" y="40" width="560" height="34" rx="17" fill="color-mix(in srgb,#c0392b 14%,transparent)" class="kp-svg-blood" stroke-width="3"/>
<text x="215" y="30" class="kp-svg-t">Capillary around the tubule (blood)</text>
<!-- glomerulus -->
<circle cx="110" cy="190" r="56" fill="color-mix(in srgb,#c0392b 10%,transparent)" class="kp-svg-blood" stroke-width="4"/>
<text x="70" y="270" class="kp-svg-t">Glomerulus</text>
<!-- tubule -->
<rect x="200" y="170" width="600" height="44" rx="22" fill="color-mix(in srgb,#c9a227 14%,transparent)" class="kp-svg-filt" stroke-width="3" stroke-dasharray="10 6"/>
<text x="215" y="240" class="kp-svg-t">Tubule (filtrate)</text>
<!-- 1 filtration -->
<path d="M166,190 H200" stroke="#c9a227" stroke-width="5" marker-end="url(#ar4g)"/>
<circle cx="182" cy="160" r="14" fill="var(--kp-teal-d)"/><text x="182" y="165" text-anchor="middle" style="font:800 13px Inter,sans-serif;fill:#fff">1</text>
<text x="128" y="128" class="kp-svg-s">Filtration</text>
<!-- 2 reabsorption (up) -->
<path d="M330,168 V84" stroke="#1a6b72" stroke-width="5" marker-end="url(#ar4t)"/><path d="M470,168 V84" stroke="#1a6b72" stroke-width="5" marker-end="url(#ar4t)"/>
<circle cx="400" cy="124" r="14" fill="var(--kp-teal-d)"/><text x="400" y="129" text-anchor="middle" style="font:800 13px Inter,sans-serif;fill:#fff">2</text>
<text x="350" y="104" class="kp-svg-s">Reabsorption (up)</text>
<!-- 3 secretion (down) -->
<path d="M610,78 V162" stroke="#6d28d9" stroke-width="5" stroke-dasharray="6 5" marker-end="url(#ar4v)"/>
<circle cx="650" cy="124" r="14" fill="var(--kp-teal-d)"/><text x="650" y="129" text-anchor="middle" style="font:800 13px Inter,sans-serif;fill:#fff">3</text>
<text x="672" y="129" class="kp-svg-s">Secretion (down, dashed)</text>
<!-- 4 excretion -->
<path d="M802,192 H876" stroke="#c9a227" stroke-width="6" marker-end="url(#ar4g)"/>
<circle cx="840" cy="160" r="14" fill="var(--kp-teal-d)"/><text x="840" y="165" text-anchor="middle" style="font:800 13px Inter,sans-serif;fill:#fff">4</text>
<text x="812" y="240" class="kp-svg-s">Excretion</text>
<text x="200" y="300" class="kp-svg-t">Excretion = Filtration − Reabsorption + Secretion</text>
</svg>
<figcaption><p class="fig-desc">Each substance follows the same four steps. Arrows up carry it from the tubule back to the blood; dashed arrows down carry it from the blood into the tubule. The urine shows only the net result.</p></figcaption>
</figure>'''

# Course map: modules as stations along a nephron-shaped path. Coordinates chosen by hand.
MAP_LABELS = [(0,44,'middle'),(0,-26,'middle'),(24,5,'start'),(24,5,'start'),(24,5,'start'),(-24,5,'end'),(0,40,'middle'),(-24,5,'end'),(-24,5,'end'),(-14,-24,'end'),(10,-26,'middle'),(24,5,'start'),(24,5,'start')]
MAP_POINTS = [(70,120),(160,118),(250,150),(300,230),(320,330),(370,420),(440,430),(480,350),(500,250),(560,180),(650,190),(740,250),(800,360)]

def course_map(modules, file_for):
    pts = MAP_POINTS
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    stations = []
    for (n, slug, short, title, q, mins, icon, routes), (x, y), (dx, dy, anchor) in zip(modules, pts, MAP_LABELS):
        href = file_for(n, slug)
        tx = x + dx
        stations.append(
            f'<a href="{href}" class="kp-st" data-kp-n="{n}" data-kp-routes="{routes}" aria-label="Module {n}: {title}">'
            f'<circle cx="{x}" cy="{y}" r="17" class="kp-st-c"/><text x="{x}" y="{y+5}" text-anchor="middle" class="kp-st-n">{n}</text>'
            f'<text x="{tx}" y="{y+dy}" text-anchor="{anchor}" class="kp-st-l">{short}</text></a>')
    return ('<svg viewBox="0 60 900 430" class="kp-map" role="img" aria-labelledby="kpm-t kpm-d">'
            '<title id="kpm-t">Course map drawn as a nephron</title>'
            '<desc id="kpm-d">Thirteen numbered stations, Module 0 to Module 12, placed along a stylized nephron from the glomerulus through the loop of Henle to the collecting duct. Each station links to its module. The module list below gives the same links.</desc>'
            '<circle cx="70" cy="120" r="44" class="kp-map-glom"/>'
            f'<path d="{d}" class="kp-map-path"/>'
            f'<path d="{d}" class="kp-map-flow"/>'
            + ''.join(stations) + '</svg>')
