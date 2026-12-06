"""Build the primary RCM social card SVG. Rasterize with resvg and export JPEG.
Manrope is bundled under its SIL Open Font License. The header uses the canonical logo. The hero uses the user-requested smooth silhouette variant (December 6, 2026).
"""
from pathlib import Path
import math, re
ROOT = Path(__file__).resolve().parents[2]
def logo(name, x, y, w, h):
    source = ROOT / 'brand/care-loop-v2/master' / name
    if name == 'care-loop-share-refined.svg':
        source = ROOT / 'tools/home' / name
    s = source.read_text()
    s = re.sub(r'<\?xml[^>]*>', '', s)
    return s.replace('<svg ', f'<svg x="{x}" y="{y}" width="{w}" height="{h}" ', 1)
def build():
    dots = []
    for y in range(0, 631, 9):
        for c in range(-12, 13):
            x = 717 + 33 * math.sin(y / 103) + c * 9
            strength = math.exp(-(c / 6) ** 2) * (.60 + .25 * math.sin(y / 119))
            dots.append(f'<circle cx="{x:.2f}" cy="{y}" r="{.65+strength:.2f}" fill="#65ddcd" opacity="{strength*.48:.3f}"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs>
<linearGradient id="bg" x2="1" y2=".5"><stop stop-color="#101c31"/><stop offset=".57" stop-color="#0b1729"/><stop offset="1" stop-color="#123b40"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#56cbb9" stop-opacity=".22"/><stop offset="1" stop-color="#56cbb9" stop-opacity="0"/></radialGradient>
<linearGradient id="accent"><stop stop-color="#edcb79"/><stop offset="1" stop-color="#9edbd5"/></linearGradient>
<linearGradient id="ray" x2=".8" y2="1"><stop stop-color="#e4c88d" stop-opacity=".17"/><stop offset="1" stop-color="#9edbd5" stop-opacity="0"/></linearGradient>
<radialGradient id="medallion" cx=".32" cy=".22" r=".85"><stop stop-color="#ffffff"/><stop offset=".58" stop-color="#faf7f0"/><stop offset="1" stop-color="#d3e3df"/></radialGradient>
<filter id="depth" x="-50%" y="-50%" width="200%" height="220%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#020d19" flood-opacity=".48"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<rect width="1200" height="630" fill="url(#bg)"/>
<g filter="url(#soft)"><path d="M200 -80L340 -80 1110 590 920 630Z" fill="url(#ray)"/><path d="M285 -80L330 -80 870 630 790 630Z" fill="url(#ray)"/></g>
<ellipse cx="957" cy="282" rx="275" ry="275" fill="url(#halo)"/>
{''.join(dots)}
{logo('rcm-horizontal-reverse.svg', 60, 48, 265, 49)}
<g font-family="Manrope" fill="#f5f7fa">
<text x="60" y="166" font-size="14" font-weight="650" letter-spacing="3" fill="#9edbd5">KIDNEY HEALTH. SHARED KNOWLEDGE.</text>
<text x="55" y="281" font-size="104" font-weight="800" letter-spacing="-5">Renal Care</text>
<text x="55" y="385" font-size="104" font-weight="800" letter-spacing="-5" fill="url(#accent)">Matters.</text>
<text x="60" y="441" font-size="24" font-weight="600" fill="#d4e1e7">Clear guidance. Confident next steps.</text>
<text x="60" y="479" font-size="19" fill="#a8bdcb">For patients, care partners, and clinicians.</text>
</g>
<circle cx="955" cy="282" r="170" fill="none" stroke="#8ad6ca" stroke-opacity=".13"/>
<circle cx="955" cy="282" r="140" fill="url(#medallion)" stroke="#ffffff" stroke-opacity=".6" filter="url(#depth)"/>
{logo('care-loop-share-refined.svg', 839, 166, 232, 232)}
<g font-family="Manrope" text-anchor="middle"><text x="955" y="467" font-size="14" font-weight="650" letter-spacing="3" fill="#a4d8cf">LEARN · UNDERSTAND · CONNECT</text></g>
<path d="M60 518H1140" stroke="#8ad6ca" stroke-opacity=".2"/>
<g font-family="Manrope" font-size="17" font-weight="600" fill="#e2eaf0"><text x="60" y="560">Guides</text><text x="151" y="560" fill="#638d96">/</text><text x="177" y="560">Calculators</text><text x="309" y="560" fill="#638d96">/</text><text x="335" y="560">Drug Index</text><text x="467" y="560" fill="#638d96">/</text><text x="493" y="560">Care Finder</text></g>
<g font-family="Manrope" font-size="15" fill="#a8bdcb"><text x="60" y="593">Free resources · Built in the Philippines</text><text x="1140" y="580" text-anchor="end" fill="#b0ded5" font-size="19">renalcarematters.com</text></g>
</svg>'''
    out = ROOT / 'images/og/rcm-home-landing-v3.svg'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg)
    return out
def render():
    import subprocess, tempfile
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        for weight in [400, 500, 600, 650, 800]:
            font = instantiateVariableFont(TTFont(ROOT / 'tools/home/Manrope.ttf'), {'wght': weight}, inplace=True)
            font.save(Path(tmp) / f'Manrope-{weight}.ttf')
        subprocess.run(['node', str(ROOT / 'tools/home/render_share_card.cjs'), tmp], check=True)
        out = ROOT / 'images/og/rcm-home-landing-v3.jpg'
        Image.open(Path(tmp) / 'card.png').convert('RGB').save(out, quality=92, optimize=True)
        assert out.stat().st_size < 300_000
        print(out)
if __name__ == '__main__':
    import sys
    print(build())
    if '--render' in sys.argv: render()
