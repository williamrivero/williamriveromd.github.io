#!/usr/bin/env python3
"""Image prompts for the Dec 5 2026 expansion modules (K04-K08, H05-H09; modules 41-50).

    python3 tools/patients_care_partners/expansion_image_prompts.py
        -> docs/tech-courses/patients-care-partners-expansion-image-prompts.md

Same house style and blocks as patients-care-partners-selfcare-image-prompts.md (hero vignette v3, simple-figure
teaching figures, tile, OG card). Hero subjects come from images.HERO_ALT, figures from images.FIGURES (the module's
lesson text is quoted in GROUNDED IN), tile/OG still-lifes from TILE below."""
import importlib.util, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HUB = "patients-care-partners"
CODES = ["K04", "K05", "K06", "K07", "K08", "H05", "H06", "H07", "H08", "H09"]
spec = importlib.util.spec_from_file_location("pcp_images", HERE / "content" / "images.py")
IMG = importlib.util.module_from_spec(spec); spec.loader.exec_module(IMG)
import sys; sys.path.insert(0, str(HERE))
from image_plan import STYLE, FIG_NEG, FIG_QC, HERO_NEG  # noqa: E402

CUR = json.loads((HERE / "content" / "curriculum.json").read_text(encoding="utf-8"))
MODS = {}
for i, m in enumerate(CUR["modules"], 1):
    m = dict(m); m["nn"] = f"{i:02d}"; m["page"] = f"{HUB}-{m['nn']}-{m['slug']}"; MODS[m["id"]] = m
TOTAL = len(MODS)

TILE = {
    "K04": "an upper-arm blood pressure monitor with its cuff neatly coiled beside a small open logbook and a pen",
    "K05": "a glass of oral rehydration solution, a folded handwritten sick-day card and a thermometer on a light table",
    "K06": "three small objects side by side: a blood-collection tube rack with capped tubes, a model of a bone and a drop-shaped water glass",
    "K07": "a soft fabric medical alert wristband on a forearm resting on a light pillow, the other arm out of frame",
    "K08": "a blood glucose meter, a small glass of juice and three glucose tablets on a bedside table at dawn",
    "H05": "a tube of fragrance-free moisturizer, a soft cotton towel and a small symptom notebook on a light surface",
    "H06": "an insulated blue cooler bag, half open, with a small white medicine box and an ice pack inside",
    "H07": "a vaccination record booklet, closed, beside a capped vaccine vial and a cotton ball on a light tray",
    "H08": "a small zippered folder labeled only with a red cross icon, a medicine list and a hospital wristband on a light table",
    "H09": "a desk calendar with one day circled in teal, a phone and a small travel bag on a light surface",
}
CAMS = [("A Single Subject Focus", "eye level, medium"), ("J Environmental Storytelling", "slightly high, medium-wide"),
        ("C Two-Person Interaction", "eye level, medium close"), ("J Environmental Storytelling", "low three-quarter, medium"),
        ("B Over-the-Shoulder", "over-the-shoulder, medium")]


def lesson_text(m, section):
    if section == "picture":
        return f'Module {m["id"]} everyday picture: {m["everydayPicture"]}'
    n = int(section.split("-")[1])
    les = m["lessons"][n - 1]
    parts = []
    for b in les["body"] if isinstance(les["body"], list) else [les["body"]]:
        if isinstance(b, str):
            parts.append(b)
        else:
            for k in ("ul", "ol"):
                if k in b:
                    parts += [f"- {x}" for x in b[k]]
            for k in ("tip", "warn", "h"):
                if k in b:
                    parts.append(b[k])
            if "cards" in b:
                parts += [f"{t}: {x}" for t, x in b["cards"]]
    return f'Module {m["id"]}, Lesson {n} "{les["title"]}": ' + re.sub(r"\*\*", "", " ".join(parts))


def block(lines):
    return "```\n" + "\n".join(lines) + "\n```\n"


def module_md(k, code):
    m = MODS[code]
    sit = m["realSituation"]
    arch, cam = CAMS[k % len(CAMS)]
    hero = (f"Square 1:1 photorealistic editorial photograph on a 2048×2048 canvas, composed to be displayed inside a CIRCULAR vignette "
            f"occupying 85–90% of the canvas diameter with a visible WHITE BORDER around the full circle (the circle never touches the canvas "
            f"edges). Composition archetype: {arch}. Camera: {cam}. Subject: {IMG.HERO_ALT[code]} All papers, screens and labels blurred; soft "
            f"natural daylight, gentle shallow depth of field, bright and airy modern Philippine setting. People are fictional Filipinos, calm, "
            f"fully clothed and treated with dignity. Visual hierarchy: hero subject 60–70% of the circle; 2–4 supporting context elements "
            f"20–30%; reserve a 20–25% TITLE SAFE ZONE on the upper-left side of soft gradient, clean wall or blurred background with no faces, "
            f"objects or callouts. Calm, reassuring, documentary-realistic grade harmonizing with clinical teal #1a6b72 and navy #0f1e2e on a "
            f"light background; soft edge falloff at the rim. Match the photographic look of the other Renal Care Academy module heroes (real "
            f"photograph, not illustration). Absolutely NO text of any kind: no title, caption, label, logo or watermark; papers, screens and "
            f"cards show only blurred marks.")
    out = [f"## Module {code} ({m['nn']} of {TOTAL}): {m['title']}\n", "**Hero (circular vignette)**\n", block([
        f"FILE NAME: images/{m['page']}-vignette-hero.png", "SKILL: williamriveromd-hero-vignette v3",
        "IMAGE TYPE: Circular vignette hero v3 (Scaffold A people)",
        "ASPECT RATIO: 1:1 (displayed inside an 85–90% inscribed circle with white margin)", "PIXEL DIMENSIONS: 2048 × 2048",
        f"COMPOSITION ARCHETYPE: {arch}", f"CAMERA: {cam}",
        "HUMAN VARIATION: Different from the previous hero: age, sex, face shape, hairstyle, clothing, posture, expression, setting, camera distance and angle",
        "AUDIENCE: Patients and care partners", f"GROUNDED IN: Module {code} real situation \"{sit['title']}\": {sit['body']}", "",
        "PROMPT:", hero, "", "NEGATIVE INSTRUCTIONS:", f"Avoid {HERO_NEG}.", "", "QUALITY CHECK:",
        "Square 2048×2048; circle 85–90% of canvas with white margin, never cropped; real-photograph look like the other Academy heroes; one "
        "dominant subject; 20–25% empty title-safe zone on the upper-left side; Filipino setting; people calm and dignified; no text or legible "
        "personal data; a different cast and camera from the previous hero."])]
    for f in [f for f in IMG.FIGURES if f["code"] == code]:
        out += [f"**Figure: {f['caption']}**  ·  skill `simple-figure`  ·  placed in `{f['section']}`\n", block([
            f"FILE NAME: images/{HUB}-{m['nn']}-{f['key']}.png", "SKILL: williamriveromd-simple-figure",
            "IMAGE TYPE: Teaching figure", "ASPECT RATIO: 16:9 landscape",
            "PIXEL DIMENSIONS: 1672 × 941 (generate at 1536 × 1024 and keep content inside the 16:9 center)",
            "AUDIENCE: Patients and care partners (plain words), and the nurses who teach them",
            f"PLACED IN: Module {code}, section \"{f['section']}\"", f"GROUNDED IN: {lesson_text(m, f['section'])}", "",
            "PROMPT:", f"Title at top in bold navy: \"{f['caption']}\". {f['alt']} Every label short and taken from the text above. {STYLE}", "",
            "NEGATIVE INSTRUCTIONS:", FIG_NEG, "", "QUALITY CHECK:", FIG_QC])]
    still = TILE[code]
    out += ["**Module tile**\n", block([
        f"FILE NAME: images/{m['page'][:len(HUB) + 3]}-card.png (generate at 1536 × 1024; prep exports 640 × 360 WebP)",
        "SKILL: williamriveromd-infographic-skill v5 (tile)", "IMAGE TYPE: Course tile (16:9, no text)", "",
        "PROMPT:", f"16:9 landscape photorealistic editorial still-life for a course tile shown as small as 320 × 180 px. Subject: {still}. One bold, "
        "instantly readable subject filling the center 60% of the frame, simple uncluttered light background (white, off-white or pale teal "
        "#eef6f7), soft daylight, gentle shadow, high-contrast silhouette so it reads at thumbnail size, colors harmonizing with teal #1a6b72 and "
        "navy #0f1e2e. Keep a 10% clear margin on every edge. Absolutely NO text, letters, numbers, logos or watermark.", "",
        "NEGATIVE INSTRUCTIONS:", "Avoid clutter, small details, faces, text of any kind, dark backgrounds, painterly or watercolor style, cartoon style, HDR.", "",
        "QUALITY CHECK:", "Readable at 320 px; one subject; light background; photographic; no text."])]
    out += ["**OG share card**\n", block([
        f"FILE NAME: images/og/{m['page']}-og.png (prep exports images/og/{m['page']}-og.jpg 1200 × 630 JPEG ≤ 300 KB)",
        "SKILL: williamriveromd-infographic-skill v5 (OG card)", "IMAGE TYPE: OG / social share card", "PIXEL DIMENSIONS: 1200 × 630 (final)", "",
        "PROMPT:", f"Social share card, final size exactly 1200 × 630 px (1.91:1). White (#ffffff) to pale teal (#eef6f7) background; generate at "
        f"1536 × 1024 and keep every element inside the central 1536 × 804 band. Left 55%: text block in Inter. Small chip at top in clinical teal "
        f"#1a6b72 with white text \"RENAL CARE ACADEMY · PATIENTS & CARE PARTNERS\". Title in bold navy #0f1e2e, three lines at most: "
        f"\"{m['title']}\". Subtitle in teal #1a6b72: \"Patients & Care Partners · Module {code} · {int(m['nn'])} of {TOTAL}\". A thin teal rule "
        f"under the title. Right 45%: a clean photorealistic still-life on a light surface: {still}, softly lit, no faces. Bottom-right: "
        f"\"© renalcarematters.com\" in small semi-transparent navy text. Spell every word exactly as given, American English.", "",
        "NEGATIVE INSTRUCTIONS:", "Avoid dark or saturated color backgrounds, extra words, misspellings, text outside the central band, cluttered "
        "collage, faces, painterly style, serif or decorative fonts. Never omit renalcarematters.com.", "",
        "QUALITY CHECK:", "Light background like the other Academy share cards; title readable at 600 px wide; spelling exact."])]
    return "\n".join(out)


def main():
    rows = []
    for c in CODES:
        m = MODS[c]
        figs = "; ".join(f"{f['caption']} (`{f['section']}`)" for f in IMG.FIGURES if f["code"] == c)
        rows.append(f"| {c}. {m['title']} | {m['realSituation']['title']} | {figs} |")
    head = (f"# Expansion modules (K04–K08, H05–H09): image prompts\n\nRenal Care Academy → Renal Patients and Care Partners → modules 41–50 "
            f"(Living with CKD before dialysis; In-center hemodialysis). Prepared December 5, 2026. American English. 50 prompts: for each module "
            f"a circular hero, two teaching figures, a tile and a share card. Same house style and rules as the main pack "
            f"(`patients-care-partners-image-prompts.md`). The pages already work without these images: missing figures are skipped and tiles "
            f"show a plain panel until the image exists.\n\nSave each PNG with the exact FILE NAME stem (and a WebP companion) into "
            f"`~/Downloads/Renal Patients & Care Partners/images-v3/`, then place them as the earlier sets were placed.\n\n"
            f"| Module | Hero (real situation) | Figures (section) |\n| --- | --- | --- |\n" + "\n".join(rows) + "\n\n")
    md = head + "\n".join(module_md(k, c) for k, c in enumerate(CODES))
    out = ROOT / "docs" / "tech-courses" / "patients-care-partners-expansion-image-prompts.md"
    out.write_text(md, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({md.count('FILE NAME')} prompts)")


if __name__ == "__main__":
    main()
