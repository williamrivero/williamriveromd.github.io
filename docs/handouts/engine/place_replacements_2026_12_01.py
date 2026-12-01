#!/usr/bin/env python3
"""Place the REPLACE-OLD figures (and the leaching-steps HANDOFF figure) in the DIET handout sources, full width.

* Writes print copies images/handouts/print/<stem>.jpg at ~300 dpi for the placed size (174 mm = 2055 px wide;
  the portrait phosphorus overview at 160 mm = 1890 px), JPEG quality 85.
* In docs/handouts/src/<slug>.html: swaps each old <figure> for the new one (class fl-fig w174, new caption),
  removes the figures marked "drop" in REPLACE-OLD.md. Idempotent. Run, then build only the touched slugs."""
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'docs' / 'handouts' / 'src'
IMG = ROOT / 'images' / 'handouts'
OUT = IMG / 'print'

# slug -> list of (old file, new stem or None, caption)
M = {
 'wgmr-cholesterol-diet-guide': [
   ('lipid-panel-reference-card-pdf.jpg', 'handout-lipid-panel-card', 'Your lipid panel in plain words: what each test measures and which direction is better. Your doctor sets your own LDL goal.'),
   ('filipino-foods-avoid-vs-embrace-pdf.jpg', 'handout-heart-healthy-filipino-swaps', 'Four everyday Filipino swaps from saturated fat to heart-healthier choices.'),
   ('dietary-fats-comparison-pdf.jpg', 'handout-dietary-fats-compared', 'The four kinds of dietary fat, where they come from, and their effect on LDL.'),
   ('heart-healthy-filipino-day-pdf.jpg', None, '')],
 'wgmr-diabetic-diet-guide': [
   ('filipino-glycemic-plate-diagram-pdf.jpg', 'handout-filipino-diabetes-plate', 'The Filipino plate for steadier blood sugar: half vegetables, a quarter protein, a quarter rice or root crop.'),
   ('filipino-food-gi-master-chart-pdf.jpg', 'handout-carb-swaps-blood-sugar', 'Carbohydrate swaps that raise blood sugar more slowly. Portion size still matters.'),
   ('filipino-dishes-modify-vs-limit-pdf.jpg', 'handout-filipino-dishes-modify-limit', 'Favorite Filipino dishes: how to modify them, and which to keep occasional.'),
   ('7-day-diabetic-meal-plan-filipino-pdf.jpg', None, '')],
 'wgmr-fiber-food-guide': [
   ('fiber-patient-education-two-types-infographic.webp', 'handout-fiber-two-types', 'Soluble fiber forms a gel; insoluble fiber adds bulk. Most plants have both.'),
   ('fiber-patient-education-three-jobs-infographic.webp', None, ''),
   ('fiber-patient-education-fiber-vs-vegetables-infographic.webp', 'handout-fiber-salad-vs-beans', 'Where the fiber really is: legumes, whole grains and vegetables give far more than a lettuce salad.'),
   ('fiber-patient-education-filipino-food-matrix-infographic.webp', 'handout-filipino-fiber-foods', 'Filipino foods ranked by fiber, with a potassium dot. If your potassium is high, choose the green-dot foods.')],
 'wgmr-gout-uric-acid-guide': [
   ('gout-what-uric-acid.webp', 'handout-gout-uric-acid-cycle', 'How gout builds up: uric acid, crystals, a flare, and the two-way link with kidney disease.'),
   ('gout-mechanism.webp', None, ''), ('gout-kidney-damage.webp', None, ''),
   ('gout-diet.webp', 'handout-gout-food-guide', 'Gout and Filipino food: flare triggers, smaller portions, and good everyday choices.'),
   ('gout-hidden-ua.webp', None, ''),
   ('gout-acute-flare.webp', 'handout-gout-flare-steps', 'During a gout flare: start your prescribed flare medicine early, rest and ice the joint, keep your uric-acid medicine, avoid alcohol and sweet drinks.'),
   ('gout-medications.webp', None, '')],
 'wgmr-holiday-kidney-syndrome-guide': [
   ('holiday-kidney-syndrome-party-food.webp', None, ''),
   ('holiday-kidney-syndrome-fiesta-plate.webp', 'handout-holiday-fiesta-plate', 'A kidney-friendlier fiesta plate beside the usual party spread.'),
   ('holiday-kidney-syndrome-fruit-trap.webp', 'handout-holiday-fruit-trap', 'The fruit trap: popular holiday fruits that are high in potassium.'),
   ('holiday-kidney-syndrome-long-gap.webp', 'handout-holiday-long-gap', 'The long gap: why a longer break between dialysis sessions is risky over the holidays.')],
 'wgmr-lpd-vlpd-diet-plan-ckd': [
   ('ketoanalogue-transamination-mechanism-visual-aid-hybrid-v2.webp', 'handout-ketoanalogue-mechanism', 'How ketoanalogues help: their carbon skeleton picks up nitrogen to form an essential amino acid, so less urea is made. Works only with a low-protein diet and enough calories.'),
   ('ketoanalogue-filipino-protein-portion-lpd-vlpd-visual-aid-hybrid-v2.webp', 'handout-lpd-vlpd-protein-portions', 'Protein portions, Filipino style. Your dietitian sets your protein and tablet amounts.')],
 'wgmr-meal-prep-fastfood-ckd': [
   ('meal-prep-fastfood-ckd-overview-infographic.webp', None, ''),
   ('meal-prep-fastfood-ckd-plate-method-infographic.webp', 'handout-ckd-plate-by-stage', 'The CKD plate changes with your stage. Your kidney team sets your own targets.'),
   ('meal-prep-cooking-methods.webp', 'handout-ckd-cooking-methods', 'Cook it kidney-friendly: steam, boil and drain, or grill.'),
   ('meal-prep-fastfood-order.webp', 'handout-fastfood-order-ckd', 'A kidney-smarter fast-food order: grilled, not fried; plain rice; water; skip the sauce and soup.')],
 'wgmr-phosphorus-food-guide': [
   ('phosphorus-ckd-overview-infographic.webp', 'handout-phosphorus-overview', 'Phosphorus and your kidneys: why it matters, where it hides, and three ways to control it.')],
 'wgmr-potassium-food-guide': [
   ('potassium-hyperkalemia-overview.webp', 'handout-potassium-lower-higher-foods', 'Lower- and higher-potassium Filipino foods. Limit potassium only if your team says so.')],
 'wgmr-sodium-food-guide': [
   ('sodium-targets.webp', 'handout-sodium-day-and-hidden', 'Your daily sodium in spoons, and where hidden sodium comes from.'),
   ('sodium-filipino-foods.webp', 'handout-sodium-filipino-swaps', 'Low-salt Filipino flavor swaps.'),
   ('sodium-cooking-swaps.webp', None, ''), ('sodium-hidden.webp', None, '')],
}
ADD = {'wgmr-potassium-food-guide': ('Leaching Technique', 'handout-potassium-leaching-steps',
       'Leaching, step by step: peel, cut small, boil in plenty of water, and throw the water away.')}


def print_copy(stem):
    src = IMG / (stem + '.png')
    im = Image.open(src).convert('RGB')
    w = 1890 if im.height > im.width else 2055
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / (stem + '.jpg')
    im.save(dst, quality=85, optimize=True, progressive=True)
    return 'print/%s.jpg' % stem, im.height > im.width


def fig_html(stem, cap):
    rel, portrait = print_copy(stem)
    cls = 'fl-fig w174 tall' if portrait else 'fl-fig w174'
    return ('<figure class="%s"><img src="../images/handouts/%s" alt="%s"><figcaption>%s</figcaption></figure>'
            % (cls, rel, cap.split(':')[0].split('.')[0], cap))


def main(slugs):
    for slug in slugs:
        p = SRC / (slug + '.html'); s = p.read_text(); n = 0
        for old, new, cap in M.get(slug, []):
            pat = re.compile(r'<figure class="fl-fig[^"]*"><img src="\.\./images/%s"[^>]*>.*?</figure>\n?' % re.escape(old), re.S)
            if not pat.search(s):
                if new and ('handouts/print/%s.jpg' % new) in s:
                    continue
                print('  not found (already placed?):', slug, old); continue
            s = pat.sub((fig_html(new, cap) + '\n') if new else '', s, count=1); n += 1
        if slug in ADD:
            head, stem, cap = ADD[slug]
            if ('print/%s.jpg' % stem) not in s:
                m = re.search(r'<h[23] class="fl-h3?"[^>]*>[^<]*%s[^<]*</h[23]>\n' % re.escape(head), s)
                if m:
                    s = s[:m.end()] + fig_html(stem, cap) + '\n' + s[m.end():]; n += 1
                else:
                    print('  heading not found', slug, head)
        p.write_text(s); print('ok', slug, n, 'changes')


if __name__ == '__main__':
    import sys
    main(sys.argv[1:] or list(M))
