#!/usr/bin/env python3
"""Place the generated images for the AF anticoagulation guide (IgA nephropathy guide model).

Usage: python3 tools/dialysis_freepass/place_images.py --src <folder with the PNGs> [--status]

- Infographics (overview, clinician overview, pt-*, md-*): Care Loop logo stamped bottom right,
  then images/<name>.png + .webp.
- Hero: resized to 1536 px (png + webp), like the other v3 vignette heroes; tile cut from it.
- OG art: title typeset over the calm left side -> images/og/<slug>-og.jpg (1200x630, <=300 KB),
  marker .final so make_placeholders.py never overwrites it; related-card thumb rebuilt.
Then run ./tools/af_guide/pipeline.sh.
"""
import argparse
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, "images")
S = "af-anticoagulation-ckd-dialysis"
INFO = [S + "-" + n for n in ("overview", "clinician-overview", "pt-balance", "pt-decide", "pt-medicines",
                              "pt-safety", "md-physiology", "md-window")]
HERO = S + "-vignette-hero"
OG = S + "-og-art"
ALL = INFO + [HERO, OG]
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
NAVY, TEAL, GOLD = (15, 30, 46), (26, 107, 114), (184, 134, 11)


def font(w, s):
    return ImageFont.truetype(F.format(w), s)


def logo(h):
    """NEW Renal Care Matters lockup (kidney-in-hand mark, Dec 9 2026), cream background keyed out, cropped tight."""
    lg = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rcm-lockup-light.png")).convert("RGBA")
    px = lg.load()
    bg = px[5, 5]
    for y in range(lg.height):
        for x in range(lg.width):
            r, g, b, a = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) < 18:
                px[x, y] = (r, g, b, 0)
    lg = lg.crop(lg.getbbox())
    return lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)


def stamp(im):
    im = im.convert("RGB")
    h = max(26, im.width // 40)
    lg = logo(h)
    pad = h // 2
    x, y = im.width - lg.width - pad * 2, im.height - h - pad * 2
    box = Image.new("RGBA", (lg.width + pad * 2, h + pad * 2), (255, 255, 255, 235))
    im.paste(box, (x - pad, y - pad), box)
    im.paste(lg, (x, y), lg)
    return im


def jpeg_under(im, path, limit=300 * 1024):
    for q in (88, 84, 80, 76, 72, 68):
        im.save(path, "JPEG", quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) <= limit:
            return q
    return q


def thumb(im, out):
    w, h = im.size
    r = max(220 / w, 160 / h)
    t = im.resize((round(w * r), round(h * r)), Image.LANCZOS)
    x, y = (t.width - 220) // 2, (t.height - 160) // 2
    t.crop((x, y, x + 220, y + 160)).save(out, "WEBP", quality=82)


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def og_card(art):
    im = art.convert("RGB")
    r = max(1200 / im.width, 630 / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - 1200) // 2
    y = (im.height - 630) // 2
    im = im.crop((x, y, x + 1200, y + 630)).convert("RGBA")
    # white wash over the calm left side so the title reads
    grad = Image.new("L", (1200, 1), 0)
    for i in range(1200):
        grad.putpixel((i, 0), int(235 * max(0.0, min(1.0, (720 - i) / 300))) if i > 420 else 235)
    wash = Image.new("RGBA", (1200, 630), (250, 250, 248, 0))
    wash.putalpha(grad.resize((1200, 630)))
    im = Image.alpha_composite(im, wash).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1200, 10], fill=TEAL)
    d.rectangle([0, 620, 1200, 630], fill=GOLD)
    d.text((64, 80), "KIDNEY + HEART", font=font("SemiBold", 24), fill=TEAL)
    yy = 128
    for ln in wrap(d, "Atrial Fibrillation and Blood Thinners in Kidney Disease", font("ExtraBold", 48), 470):
        d.text((64, yy), ln, font=font("ExtraBold", 48), fill=NAVY)
        yy += 58
    yy += 10
    for ln in wrap(d, "Stroke, bleeding and the choice on dialysis, for patients and clinicians.", font("Medium", 25), 440):
        d.text((64, yy), ln, font=font("Medium", 27), fill=(60, 72, 90))
        yy += 38
    lg = logo(60)
    im.paste(lg, (64, 540), lg)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    src = os.path.expanduser(a.src)
    have = {n for n in ALL if os.path.exists(os.path.join(src, n + ".png"))}
    if a.status:
        for n in ALL:
            print(("✓ " if n in have else "· ") + n + ".png")
        return
    for n in INFO:
        if n in have:
            im = stamp(Image.open(os.path.join(src, n + ".png")))
            im.save(os.path.join(IMG, n + ".png"), optimize=True)
            im.save(os.path.join(IMG, n + ".webp"), "WEBP", quality=82)
            print("figure", n, im.size)
    if HERO in have:
        im = Image.open(os.path.join(src, HERO + ".png")).convert("RGB")
        if im.width > 1536:
            im = im.resize((1536, 1536), Image.LANCZOS)
        im.save(os.path.join(IMG, HERO + ".png"), optimize=True)
        im.save(os.path.join(IMG, HERO + ".webp"), "WEBP", quality=84)
        im.resize((768, 768), Image.LANCZOS).save(os.path.join(IMG, S + "-tile.webp"), "WEBP", quality=84)
        print("hero", HERO)
    if OG in have:
        card = og_card(Image.open(os.path.join(src, OG + ".png")))
        out = os.path.join(IMG, "og", S + "-og.jpg")
        q = jpeg_under(card, out)
        open(out[:-4] + ".final", "w").write("final art placed\n")
        thumb(card, os.path.join(IMG, S + "-rg-thumb.webp"))
        print("og", q, os.path.getsize(out))
    print("placed", len(have), "of", len(ALL), "· now run ./tools/af_guide/pipeline.sh")


if __name__ == "__main__":
    main()
