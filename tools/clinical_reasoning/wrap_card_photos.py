"""Wrap AI-generated card photographs into the 900x506 editorial SVGs used by Renal Rounds cards.

Usage: python3 tools/clinical_reasoning/wrap_card_photos.py SRC_DIR slug [slug ...]
SRC_DIR holds <slug>.jpg or <slug>.png. Each photo is center-cropped to 16:9, resized to 1400 px,
embedded as JPEG, and given a title, a description and the small site attribution.
Entries are added to editorial_photos.json (prompt summaries from role_cases / nutrition_cases titles).
"""
import base64, io, json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'images' / 'clinical-reasoning'
META = Path(__file__).with_name('editorial_photos.json')


def wrap(src, slug, title):
    p = next((src / f'{slug}{ext}' for ext in ('.jpg', '.png') if (src / f'{slug}{ext}').exists()), None)
    if p is None:
        raise SystemExit(f'missing photo for {slug}')
    im = Image.open(p).convert('RGB')
    w, h = im.size
    th = round(w * 9 / 16)
    if th <= h:
        top = (h - th) // 2
        im = im.crop((0, top, w, top + th))
    else:
        tw = round(h * 16 / 9); left = (w - tw) // 2
        im = im.crop((left, 0, left + tw, h))
    im = im.resize((1400, 788), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=82, optimize=True, progressive=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="506" viewBox="0 0 900 506">'
           f'<title>{esc(title)} — fictional editorial scene</title>'
           '<desc>AI-generated photorealistic illustration; not a real patient photograph or diagnostic evidence.</desc>'
           f'<image width="900" height="506" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64}"/>'
           '<text x="888" y="496" text-anchor="end" font-family="DM Sans, Inter, Arial, sans-serif" font-size="11" '
           'fill="#ffffff" fill-opacity=".85" stroke="#071B42" stroke-opacity=".55" stroke-width="2" paint-order="stroke">'
           '© renalcarematters.com</text></svg>')
    (OUT / f'{slug}-editorial.svg').write_text(svg)
    return len(svg)


def main():
    src = Path(sys.argv[1]); slugs = sys.argv[2:]
    sys.path.insert(0, str(ROOT))
    from tools.clinical_reasoning.content import CASES
    by = {c['slug']: c for c in CASES}
    meta = json.loads(META.read_text())
    have = {m['slug'] for m in meta}
    for s in slugs:
        c = by[s]
        n = wrap(src, s, c['topic'])
        print(f'{s}: {n//1024} KB')
        if s not in have:
            meta.append({'slug': s, 'asset': f'/images/clinical-reasoning/{s}-editorial.svg', 'mode': 'OpenAI gpt-image-2 (high, 1536x1024)',
                         'prompt': f'Photorealistic editorial scene for "{c["title"]}"; fictional Filipino patient and kidney team ({c["context"]}).',
                         'disclosure': 'AI-generated fictional editorial scene'})
    META.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
