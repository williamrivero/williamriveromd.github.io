"""Apply the Guides 3D library flythrough. Run from any directory; preview only until approved."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
def apply():
    page = ROOT / 'guides/index.html'
    text = page.read_text()
    css = (ROOT / 'assets/guides-flythrough.css').read_text()
    js = (ROOT / 'assets/guides-flythrough.js').read_text()
    text = re.sub(r'<style id="glfly-css">.*?</style>', '', text, flags=re.S)
    text = text.replace('</head>', '<style id="glfly-css">' + css + '</style></head>', 1)
    pattern = r'(<!-- GL-(?:MASK|FLY)-START -->)(.*?)(<!-- GL-(?:MASK|FLY)-END -->)'
    match = re.search(pattern, text, re.S)
    if not match: raise RuntimeError('Guide panel not found')
    panel = re.sub(r'<script>.*?</script>', '', match[2], flags=re.S)
    panel = re.sub(r'<a[^>]*class="latest-card[^"]*"[^>]*>.*?</a>', '', panel, flags=re.S)
    panel = panel.replace('gl-visual glm"', 'gl-visual glm glf"')
    panel = panel.replace('INSIDE THE LIBRARY', 'EXPLORE THE LIBRARY').replace('· NEXT READ', '· 3D FLYTHROUGH')
    panel = panel.replace('Tap a guide to open it', 'Your next chapter')
    panel = panel.replace('<span class="glm-ring"', '<span class="glm-ring"')
    text = text[:match.start()] + '<!-- GL-FLY-START -->' + panel + '<script>' + js + '</script><!-- GL-FLY-END -->' + text[match.end():]
    page.write_text(text)
if __name__ == '__main__': apply()
