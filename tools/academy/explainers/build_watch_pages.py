#!/usr/bin/env python3
"""Watch pages for the cartoon explainers (Nov 28 2026, Dr. Rivero).

Facebook, Messenger and Viber show a link as a preview card and never play a video hosted on another site, so each
explainer gets a small page, /watch/<name>, whose share card is the video's own frame with a big play button and its
length. Tapping the card opens the page with the video and a button to the tool. The Share button on each embedded
video shares this page.

Writes:
  watch/index.html                     the Videos page, /watch/ (every explainer in groups, played in the video lightbox)
  images/og/watch/index.jpg            its share card
  watch/<name>.html                    the watch page (canonical https://renalcarematters.com/watch/<name>)
  images/og/watch/<name>.<hash>.jpg    1200 x 630 share card (play button + length), under 300 KB, plus a .webp companion

Run after adding or re-rendering an explainer:
    python3 tools/academy/explainers/build_watch_pages.py
"""
import html
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[3]
SITE = "https://renalcarematters.com"
FONT = next((str(p) for p in [Path("/usr/share/fonts/opentype/inter/Inter-Bold.otf"), Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")] if p.exists()), "Inter-Bold.otf")

VIDEOS = [
    {"name": "renal-arcade", "video": "/videos/arcade/renal-arcade-teaser.mp4",
     "poster": "videos/arcade/renal-arcade-teaser.jpg", "kind": "Teaser",
     "title": "Renal Arcade: 13 little escapes",
     "desc": "A one-minute teaser of the Renal Arcade: thirteen free browser games with kidney knowledge along the way, "
             "for patients and families, the dialysis team, students and doctors, and the whole unit. Play a little. Learn a little.",
     "tool": "/renal-arcade", "tool_label": "Open the Renal Arcade", "script": "renal-arcade"},
    {"name": "custom-curriculum", "video": "/videos/academy/custom-curriculum-explainer.mp4",
     "poster": "videos/academy/custom-curriculum-explainer.jpg",
     "title": "Custom Curriculum Builder: Create a Learning Path for Your Team",
     "desc": "Choose selected Academy modules, share one assignment link or QR code, follow browser-local progress, and document completion with a certificate and module-results record. Videos stream and require internet access.",
     "tool": "/academy/custom-curriculum", "tool_label": "Open Custom Curriculum Builder", "script": "custom-curriculum"},
    {"name": "kidney-care", "video": "/videos/kidney-care/kidney-care-finder-explainer.mp4",
     "poster": "videos/kidney-care/kidney-care-finder-explainer.jpg",
     "title": "How to use Kidney Care Finder: a cartoon explainer",
     "desc": "Find listed kidney care across the Philippines. Learn city shortcuts, street and landmark search, the 25 km search area, drive-time areas, care filters, map layers (borders, population, satellite, 3D), weather, places to stay, directions and favorites.",
     "tool": "/kidney-care/", "tool_label": "Open Kidney Care Finder", "script": "kidney-care",
     "captions": "/videos/kidney-care/kidney-care-finder-explainer.en.vtt"},
    {"name": "atlas", "video": "/videos/guides/atlas-explainer.mp4",
     "poster": "videos/guides/atlas-explainer.jpg",
     "title": "How to use the Nephrology Visual Atlas: a cartoon explainer",
     "desc": "A walkthrough of 212 illustrated kidney plates: search, the nine categories, filters and saved plates, "
             "the plate view with teaching points, Test yourself and Quiz me, the 3D models, the radiology and biopsy cases, "
             "and the Imago app. Free.",
     "tool": "/atlas/", "tool_label": "Open the Atlas", "script": "atlas"},
    {"name": "physiology", "video": "/videos/physiology/physiology-explainer.mp4",
     "poster": "videos/physiology/physiology-explainer.jpg",
     "title": "How to use the Normal Kidney Physiology course: a cartoon explainer",
     "desc": "A walkthrough of the free 13-part course: the course map, Module 0 and the module cards, Then and now, the Balance "
             "Explorer, and inside a module the question, objectives, mental model, prediction, sections, figures, review "
             "questions, teaching notes, side rail, Listen, Focus mode, bookmarks and progress. Free.",
     "tool": "/guides/normal-kidney-physiology", "tool_label": "Open the course", "script": "physiology"},
    {"name": "journal-club", "video": "/videos/journal-club/journal-club-explainer.mp4",
     "poster": "videos/journal-club/journal-club-explainer.jpg",
     "title": "How to use the Journal Club: a cartoon explainer",
     "desc": "A walkthrough of the appraisals: searching and filtering them by topic or verdict label, the checklist for "
             "judging any study, recording your own verdict before you read ours and comparing the two, the visual "
             "abstract, the order every appraisal follows, the reading tools, and the guides each study changed. Free.",
     "tool": "/journal-club/", "tool_label": "Open the Journal Club", "script": "journal-club"},
    {"name": "renal-rounds", "video": "/videos/clinical-reasoning/renal-rounds-explainer.mp4",
     "poster": "videos/clinical-reasoning/renal-rounds-explainer.jpg",
     "title": "How to use Renal Rounds: a cartoon explainer",
     "desc": "A walkthrough of the clinician case discussions: the four care settings, finding a case with search and "
             "filters, and working through one case: the presentation, the evidence, a question, Check my reasoning, "
             "the new clinical developments, and the discussion, algorithm, handover and references. All cases are fictional. Free.",
     "tool": "/clinical-reasoning/", "tool_label": "Open Renal Rounds", "script": "renal-rounds"},
    {"name": "rx-check", "video": "/videos/tools/rx-check-explainer.mp4",
     "poster": "videos/tools/rx-check-explainer.jpg",
     "title": "How to use Renal Rx Check: a cartoon explainer",
     "desc": "A walkthrough of Renal Rx Check, the kidney dose and safety check for clinicians: reading a pasted, PDF or photographed "
             "prescription, kidney function (CKD-EPI 2021 eGFR and Cockcroft-Gault CrCl), the setting, medicines, herbs and "
             "supplements, the traffic-light summary with reviewed kidney doses and graded interactions, recording your decisions, "
             "Check before prescribing, and the PDF summary. Recommendations only; the prescriber decides. Free.",
     "tool": "/drugs/rx-check", "tool_label": "Open Renal Rx Check", "script": "rx-check"},
    {"name": "lab-interpreter", "video": "/videos/tools/lab-interpreter-explainer.mp4",
     "poster": "videos/tools/lab-interpreter-explainer.jpg",
     "title": "How to use the Lab Interpreter: a cartoon explainer",
     "desc": "A walkthrough of the Lab Interpreter: reading a PDF or photo of a lab report on your device, setting the clinical "
             "context, the color badges and interpretations panel by panel, the derived calculations, the PDF report card, and "
             "comparing reports from different dates in a lab flow sheet. Decision support, not a diagnosis. Free.",
     "tool": "/guides/lab-interpreter-guide", "tool_label": "Open the Lab Interpreter", "script": "lab-interpreter"},
    {"name": "cibus", "video": "/videos/tools/cibus-explainer.mp4",
     "poster": "videos/tools/cibus-explainer.jpg",
     "title": "Meet Cibus, the Food Label Scanner",
     "desc": "A walkthrough of Cibus, the Food Label Scanner on your phone: set whose targets, then three checks one at a "
             "time. The Barcode Check reads the barcode on the phone and, if you allow it, looks the product up in the Cibus "
             "database or Open Food Facts; the Ingredients Check flags phosphate, potassium and sodium additives and cancer "
             "classifications; the Nutrition Facts Check judges one serving against the patient's own targets for one meal, with unknown never "
             "counted as zero. Save, share, and install it to work with no signal. Free.",
     "tool": "/guides/ckd-label-scanner", "tool_label": "Open Cibus", "script": "cibus"},
    {"name": "nutrition-rx", "video": "/videos/tools/nutrition-rx-explainer.mp4",
     "poster": "videos/tools/nutrition-rx-explainer.jpg",
     "title": "How to use the CKD Nutrition Calculator & Meal Planner",
     "desc": "A walkthrough of the CKD Nutrition Calculator & Meal Planner: the patient profile, "
             "the protein strategy, clinical modifiers and allergies, 19 cuisines (Filipino, eight regional Filipino kitchens and "
             "international ones), dialysis days, budget and food texture, the daily targets and mineral limits, the Diet Prescription "
             "Summary, the 7-day meal plan with Swap and New week, and the signed PDF. Fictional patient. Free.",
     "tool": "/guides/calc-ckd-nutrition-rx", "tool_label": "Open the Nutrition Calculator", "script": "nutrition-rx"},
    {"name": "kidney-kitchen", "video": "/videos/tools/kidney-kitchen-explainer.mp4",
     "poster": "videos/tools/kidney-kitchen-explainer.jpg",
     "title": "How to use the Kidney Kitchen",
     "desc": "A walkthrough of the Kidney Kitchen: 365 kidney-friendly recipes with a Nutrition Facts label for your plate, "
             "the My kidney profile tab, the My Kidney-fit Score (our own estimate, not a clinical test), filters and search by "
             "recipe number, rice swaps, Cook mode, Plan my week with the grocery list and calendar, the Learn to cook lessons, "
             "the dairy and fruits-and-drinks resources, and the Tagalog switch. Made-up sample profile. Free.",
     "tool": "/kidney-kitchen/", "tool_label": "Open the Kidney Kitchen", "script": "kidney-kitchen"},
    {"name": "nutrition-tools", "video": "/videos/tools/nutrition-tools-explainer.mp4",
     "poster": "videos/tools/nutrition-tools-explainer.jpg",
     "title": "How to use the Nutrition Tools: a cartoon explainer",
     "desc": "A walkthrough of the three CKD nutrition tools that share one patient profile: the Nutrition Prescription Calculator "
             "(daily targets, protein strategy, the diet prescription, a 7-day Filipino meal plan and PDF), the Recipe Analyzer "
             "(a dish per serving against the meal budget, with changes that would help) and the Food Label Scanner. Free.",
     "tool": "/guides/calc-ckd-nutrition-rx", "tool_label": "Open the Nutrition Calculator", "script": "nutrition-tools"},
    {"name": "guides", "video": "/videos/guides/guides-explainer.mp4",
     "poster": "videos/guides/guides-explainer.jpg",
     "title": "How to use the Guides: a cartoon explainer",
     "desc": "A tour of the free kidney health guides on renalcarematters.com: search and categories, the Patients and "
             "Clinicians tabs, four languages, tap-to-define words, Focus mode, Listen, bookmarks and the sources.",
     "tool": "/guides/", "tool_label": "Open the Guides", "script": "guides"},
    {"name": "handouts", "video": "/videos/handouts/handouts-explainer.mp4",
     "poster": "videos/handouts/handouts-explainer.jpg",
     "title": "How to use Handouts & Booklets: a cartoon explainer",
     "desc": "A tour of the free printable handouts on renalcarematters.com: finding one, opening its own page, printing at 100% on A4, "
             "filling it in on screen, putting several in one PDF, the QR code to the full guide, and Prepare and print for clinicians. Free.",
     "tool": "/downloads/", "tool_label": "Open Handouts & Booklets", "script": "handouts"},
    # Taglish videos from the RCM Social Media project (Jan 2 2027, William). The Dec 1 2026 cartoons stay on the site as
    # backups: videos/handouts/epo-injection-explainer.mp4 and insulin-injection-explainer.mp4.
    {"name": "epo-injection", "video": "/videos/handouts/epo-home-injection-explainer.mp4",
     "poster": "videos/handouts/epo-home-injection-explainer.jpg", "kind": "Taglish video", "lang": "fil",
     "captions": "/videos/handouts/epo-home-injection-explainer.en.vtt",
     "title": "EPO Injection sa Bahay: Tamang Turok at Tamang Pagtatabi",
     "desc": "How to inject a prefilled EPO syringe at home and keep it cold, in Taglish with English subtitles: storage limits for each "
             "brand, what to do in a brownout, the blood pressure check, injection sites and steps, sharps, and when to go to the "
             "emergency room. For people already taught by a nurse or doctor. Free. The voice and pictures are AI-generated.",
     "tool": "/downloads/rcm-epo-home-injection.pdf", "tool_label": "Open the handout (PDF)", "script": "epo-home-injection"},
    {"name": "insulin-injection", "video": "/videos/handouts/insulin-pen-explainer.mp4",
     "poster": "videos/handouts/insulin-pen-explainer.jpg", "kind": "Taglish video", "lang": "fil",
     "captions": "/videos/handouts/insulin-pen-explainer.en.vtt",
     "title": "Insulin Pen: Tamang Turok at Tamang Pagtatabi",
     "desc": "How to inject insulin with a pen and store it in Philippine heat, in Taglish with English subtitles: the 2-unit safety "
             "test, holding for 10 seconds, changing sites, brownouts, and low blood sugar. Using a vial and syringe? The steps are in "
             "the handout. Free. The voice and pictures are AI-generated.",
     "tool": "/downloads/rcm-insulin-injection-guide.pdf", "tool_label": "Open the handout (PDF)", "script": "insulin-pen"},
    {"name": "glp1-injection", "video": "/videos/handouts/glp1-injection-explainer.mp4",
     "poster": "videos/handouts/glp1-injection-explainer.jpg", "kind": "Taglish video", "lang": "fil",
     "captions": "/videos/handouts/glp1-injection-explainer.en.vtt",
     "title": "Semaglutide at Tirzepatide Pen: Tamang Turok at Tamang Pagtatabi",
     "desc": "How to use a weekly semaglutide or tirzepatide pen, in Taglish with English subtitles: buying safely, cold storage, how "
             "long an opened pen lasts, injection steps, missed doses, and warning signs. For people with a prescription. Free. "
             "The voice and pictures are AI-generated.",
     "tool": "/guides/glp1-ozempic-ckd", "tool_label": "Read the guide", "script": "glp1-injection"},
    {"name": "megacode-shared-monitor", "video": "/videos/academy/megacode-shared-monitor-explainer.mp4",
     "poster": "videos/academy/megacode-shared-monitor-explainer.jpg",
     "title": "The shared monitor display: a 1-minute explainer",
     "desc": "How the Megacode Practice Lab turns a second screen into a bedside monitor: rhythms, capnography, "
             "the defibrillator and rhythm playlists. Free on the Renal Care Academy.",
     "tool": "/academy/resuscitation-lab-practice#explainer", "tool_label": "Open the Megacode Practice Lab",
     "script": "megacode-shared-monitor"},
    {"name": "med-scheduler", "video": "/videos/dosis/med-scheduler-explainer.mp4",
     "poster": "videos/dosis/med-scheduler-explainer.jpg",
     "title": "Med Scheduler: how it works",
     "desc": "Drop in a prescription PDF or photo, check each medicine, and get one clear daily timetable around meals, bedtime "
             "and dialysis days, with phone alarms that last as long as the supply. Free in Dosis, the Drug Index on renalcarematters.com. For clinicians.",
     "tool": "/drugs/med-scheduler", "tool_label": "Open the Med Scheduler", "script": "med-scheduler"},
    {"name": "calculo", "video": "/videos/calculo/calculo-explainer.mp4",
     "poster": "videos/calculo/calculo-explainer.jpg",
     "title": "Meet Calculo: a cartoon explainer",
     "desc": "More than 250 free clinical calculators across every specialty: search, sample data, shared patient inputs, "
             "formulas and sources, and one download for use with no signal.",
     "tool": "/guides/calculators", "tool_label": "Open the calculators", "script": "calculo"},
    {"name": "study-tools", "video": "/videos/academy/study-tools-explainer.mp4",
     "poster": "videos/academy/study-tools-explainer.jpg",
     "title": "Renal Care Academy study tools: a cartoon explainer",
     "desc": "How to move through an Academy module and use every study tool: the section bar and search, Focus mode, "
             "Listen, highlights, notes and bookmarks, glossary lookup, interactive cases, the review deck, preceptor "
             "sign-off, resume, the certificate and the Schola app for offline study.",
     "tool": "/academy/#tools", "tool_label": "Open the Academy", "script": "study-tools"},
    {"name": "emergency-readiness", "video": "/videos/academy/emergency-readiness-explainer.mp4",
     "poster": "videos/academy/emergency-readiness-explainer.jpg",
     "title": "Welcome to Emergency Readiness: a cartoon explainer",
     "desc": "A tour of the Renal Care Academy's Emergency Readiness section: act with the emergency quick cards, learn "
             "with the Resuscitation Lab and Disaster Preparedness courses, practice with the Megacode lab and Disaster "
             "Drills, see which level each role needs, and take it all offline with Paratus.",
     "tool": "/academy/emergency-readiness", "tool_label": "Open Emergency Readiness", "script": "emergency-readiness"},
    {"name": "disaster-drills", "video": "/videos/academy/disaster-drills-explainer.mp4",
     "poster": "videos/academy/disaster-drills-explainer.jpg",
     "title": "Disaster Drills: a cartoon explainer",
     "desc": "How a dialysis unit runs the Disaster Drills lab: a tabletop simulator, a call-down drill timer and an "
             "evacuation sheet, plus ten branching cases. Free, and nothing leaves your device.",
     "tool": "/academy/disaster-preparedness-practice", "tool_label": "Open Disaster Drills", "script": "disaster-drills"},
    {"name": "paratus", "video": "/videos/paratus/paratus-explainer.mp4",
     "poster": "videos/paratus/paratus-explainer.jpg",
     "title": "Meet Paratus: a cartoon explainer",
     "desc": "Paratus, the emergency readiness app for dialysis teams: 19 emergency quick cards, the Resuscitation Lab "
             "and Disaster Preparedness courses, megacode and disaster drills, all working offline. Free.",
     "tool": "/academy/emergency-readiness", "tool_label": "Open Emergency Readiness", "script": "paratus"},
    {"name": "interaction-checker", "video": "/videos/dosis/interaction-checker-explainer.mp4",
     "poster": "videos/dosis/interaction-checker-explainer.jpg",
     "title": "Interaction Checker: a cartoon explainer",
     "desc": "Add a patient's medicines and see graded interactions, kidney checks and kidney dosing. "
             "Free in Dosis, the Drug Index on renalcarematters.com. For clinicians.",
     "tool": "/drugs/interactions", "tool_label": "Open the Interaction Checker", "script": "interaction-checker"},
    {"name": "drug-index", "video": "/videos/dosis/drug-index-explainer.mp4",
     "poster": "videos/dosis/drug-index-explainer.jpg",
     "title": "Meet Drug Reference and Dosis: a cartoon explainer",
     "desc": "Every FDA Philippines-registered drug product in one free index: official U.S. and EU label text, "
             "kidney dosing, interaction checks and a med scheduler, with one download for use with no signal.",
     "tool": "/drugs/", "tool_label": "Open the Drug Index", "script": "drug-index"},
]



def duration(path: Path) -> str:
    s = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                             capture_output=True, text=True, check=True).stdout.strip())
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def card(v: dict, dur: str, out: Path) -> None:
    im = Image.open(REPO / v["poster"]).convert("RGB")
    w, h = 1200, 630
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    top = (im.height - h) // 2
    im = im.crop((0, top, w, top + h))
    # darken slightly so the play button reads
    shade = Image.new("RGB", (w, h), (8, 16, 30))
    im = Image.blend(im, shade, 0.28)
    d = ImageDraw.Draw(im, "RGBA")
    cx, cy, r = w // 2, h // 2, 92
    halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((cx - r - 18, cy - r - 18, cx + r + 18, cy + r + 18), fill=(0, 0, 0, 110))
    im.paste(halo.filter(ImageFilter.GaussianBlur(14)), (0, 0), halo.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 240))
    t = r * 0.62
    d.polygon([(cx - t * 0.45, cy - t * 0.75), (cx - t * 0.45, cy + t * 0.75), (cx + t * 0.85, cy)], fill=(14, 74, 80, 255))
    f = ImageFont.truetype(FONT, 30)
    # the play mark is drawn: the embedded fonts have no U+25B6 glyph (it rendered as a missing-glyph box)
    tw = d.textlength(dur, font=f)
    x0 = w - tw - 84
    d.rounded_rectangle((x0, h - 74, w - 24, h - 24), radius=14, fill=(15, 23, 42, 220))
    d.polygon([(x0 + 20, h - 62), (x0 + 20, h - 36), (x0 + 42, h - 49)], fill=(255, 255, 255))
    d.text((x0 + 54, h - 68), dur, font=f, fill=(255, 255, 255))
    f2 = ImageFont.truetype(FONT, 26)
    d.rounded_rectangle((24, h - 74, 24 + d.textlength("Watch on renalcarematters.com", font=f2) + 32, h - 24), radius=14,
                        fill=(14, 74, 80, 235))
    d.text((40, h - 66), "Watch on renalcarematters.com", font=f2, fill=(255, 255, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    q = 88
    while True:
        im.save(out, "JPEG", quality=q, optimize=True, progressive=True)
        if out.stat().st_size < 300_000 or q <= 60:
            break
        q -= 6


def transcript(v: dict) -> str:
    p = REPO / "tools" / "academy" / "explainers" / v["script"] / "script.txt"
    return html.escape(" ".join(p.read_text(encoding="utf-8").split("\n")).strip()) if p.exists() else ""


# Groups on the Videos page, in page order; a video in VIDEOS but in no group lands in "More videos".
GROUPS = [
    ("Renal Arcade", "A one-minute look at the free kidney-themed browser games.", ["renal-arcade"]),
    ("Finding kidney care", "Using service filters, map layers, facility details and favorites.", ["kidney-care"]),
    ("Guides, the Journal Club, Renal Rounds, Physiology and the Atlas", "Finding a guide, appraising a new study with us, working through a case in Renal Rounds, moving through the Normal Kidney Physiology course, and finding your way around the Nephrology Visual Atlas.", ["guides", "journal-club", "renal-rounds", "physiology", "atlas"]),
    ("Renal Care Academy", "How to move through a module and use the study tools.", ["study-tools", "custom-curriculum"]),
    ("Emergency Readiness", "A tour of the section, Paratus, the Megacode Practice Lab's monitor display and the Disaster Drills.",
     ["emergency-readiness", "paratus", "megacode-shared-monitor", "disaster-drills"]),
    ("Drug Index and Dosis", "Finding a medicine, checking interactions and building a medicine schedule.",
     ["drug-index", "interaction-checker", "med-scheduler"]),
    ("Clinical tools: Renal Rx Check, Lab Interpreter, Nutrition Tools, Kidney Kitchen and Cibus", "Checking a prescription for the kidney, reading a lab report, setting and checking a CKD diet, cooking kidney-friendly meals, and scanning a food label.",
     ["rx-check", "lab-interpreter", "nutrition-rx", "nutrition-tools", "kidney-kitchen", "cibus"]),
    ("Calculators and Calculo", "Clinical calculators across every specialty, online or offline.", ["calculo"]),
    ("Handouts and medicines at home", "How to use the printable handouts, and how to inject EPO, insulin, semaglutide and tirzepatide at home, step by step.",
     ["handouts", "epo-injection", "insulin-injection", "glp1-injection"]),
]


def index_card(out: Path) -> None:
    """1200 x 630 share card for /watch/: the video frames in a 4 x 2 grid under a title band."""
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), (15, 34, 60))
    d = ImageDraw.Draw(im, "RGBA")
    fb, f2 = ImageFont.truetype(FONT, 50), ImageFont.truetype(FONT, 25)
    d.text((40, 36), "How-to videos", font=fb, fill=(255, 255, 255))
    d.text((42, 104), "Short cartoon explainers for the tools on renalcarematters.com", font=f2, fill=(178, 222, 226))
    names = [v["name"] for v in VIDEOS if (REPO / v["poster"]).exists()][:8]
    tw, th, gap, x0, y0 = 270, 152, 20, 40, 170
    for i, n in enumerate(names):
        v = next(v for v in VIDEOS if v["name"] == n)
        t = Image.open(REPO / v["poster"]).convert("RGB").resize((tw, th), Image.LANCZOS)
        x, y = x0 + (i % 4) * (tw + gap), y0 + (i // 4) * (th + gap)
        mask = Image.new("L", (tw, th), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw, th), 12, fill=255)
        im.paste(t, (x, y), mask)
        cx, cy, r = x + tw // 2, y + th // 2, 22
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 235))
        d.polygon([(cx - 7, cy - 11), (cx - 7, cy + 11), (cx + 12, cy)], fill=(14, 74, 80, 255))
    f3 = ImageFont.truetype(FONT, 24)
    label = "Watch on renalcarematters.com/watch"
    d.rounded_rectangle((40, h - 78, 40 + d.textlength(label, font=f3) + 32, h - 32), radius=14, fill=(26, 107, 114, 255))
    d.text((56, h - 72), label, font=f3, fill=(255, 255, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "JPEG", quality=84, optimize=True, progressive=True)

# ---------- page shell: the same look as the site's own pages (Nov 29 2026, Dr. Rivero: "it has to follow the style of
# the other pages as well") — site header and menu, Inter/Manrope, Auto/Light/Dim/Dark/E-paper with the round theme
# button, a hero band (animated on the Videos page, like the Academy, Calculators and Drug Index heroes), site footer.
# Dark rules use [data-theme~="dark"] so build_theme_dim.py does not re-date the Dim CSS site-wide; Dim follows them.

def site_header() -> str:
    """The site header every page carries (EXPLORE + the plain link row, replaced by the menu script). patch_site_nav.py
    also scans watch/, so later menu changes reach these pages."""
    import sys
    sys.path.insert(0, str(REPO))
    import patch_site_nav as psn
    links = "".join(f'<a href="{href}">{label}</a>' for _, label, href in psn.NAV_ORDER)
    return (f'<header class="site-header">\n  <a href="https://renalcarematters.com" class="brand">EXPLORE</a>\n'
            f'  <nav class="header-nav">{links}</nav>{psn.script_tag()}\n</header>')


def theme_block(rel: str) -> str:
    """The current pre-paint theme bootstrap (same block patch_theme_modes.py writes), so a rebuild never strips it."""
    import sys
    sys.path.insert(0, str(REPO))
    import patch_theme_modes as ptm
    return ptm.current_block(rel=rel)


FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;display=swap" onload="this.onload=null;this.rel=\'stylesheet\'">\n'
         '<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;display=swap"></noscript>')

BASE_CSS = """:root{--navy:#1F3864;--teal:#1A6B72;--dteal:#0e4a50;--gold:#d4af4f;--bg:#f4f6f9;--card:#fff;--text:#1e2a38;--text-mid:#3d4a5c;--muted:#5b6678;--border:#dde3ec;--soft:#eef2f7;}
html[data-theme~="dark"]{--bg:#0f1520;--card:#172235;--text:#e6ebf2;--text-mid:#c3cbd8;--muted:#9ba6b8;--border:#2c3a52;--soft:#1d2a40;--teal:#4fb3b8;--dteal:#8fd3d8;}
*{box-sizing:border-box;}
body{margin:0;background:var(--bg);color:var(--text);font:400 16px/1.6 Manrope,Inter,system-ui,-apple-system,"Segoe UI",sans-serif;}
a{color:var(--teal);}
.site-header{background:#1F3864;padding:0 24px;display:flex;align-items:center;justify-content:center;justify-content:safe center;gap:22px;height:56px;position:sticky;top:0;z-index:100;box-shadow:0 2px 8px rgba(0,0,0,.2);border-bottom:1px solid rgba(255,255,255,.08);}
.site-header .brand,.header-nav a{color:rgba(255,255,255,.75);text-decoration:none;font:600 .78rem/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;transition:color .2s;white-space:nowrap;}
.site-header .brand{flex-shrink:0;}
.header-nav{display:flex;gap:22px;align-items:center;min-width:0;overflow-x:auto;scrollbar-width:none;}
.header-nav::-webkit-scrollbar{display:none;}
.site-header .brand:hover,.header-nav a:hover{color:#fff;}
.header-nav a.is-current{color:#d4af4f;pointer-events:none;}
.w-hero{position:relative;overflow:hidden;background:linear-gradient(135deg,#e2f1ee 0%,#eef2fb 52%,#fdf4ea 100%);border-bottom:1px solid var(--border);}
html[data-theme~="dark"] .w-hero{background:linear-gradient(135deg,#0f2a2c 0%,#16203a 55%,#2a1f14 100%);}
.w-hero .in{position:relative;z-index:2;max-width:1120px;margin:0 auto;padding:40px 20px 34px;}
.w-crumb{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 12px;font:700 13.5px/1.3 Inter,system-ui,sans-serif;color:var(--muted);}
.w-crumb a{color:var(--teal);text-decoration:none;} .w-crumb a:hover{text-decoration:underline;}
.w-tag{display:inline-block;font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--dteal);background:rgba(26,107,114,.12);border:1px solid rgba(26,107,114,.22);border-radius:999px;padding:7px 12px;}
html[data-theme~="dark"] .w-tag{background:rgba(143,211,216,.1);border-color:rgba(143,211,216,.3);}
.w-hero h1{font:800 clamp(28px,4.6vw,46px)/1.12 Inter,system-ui,sans-serif;letter-spacing:-.02em;color:var(--navy);margin:14px 0 10px;max-width:900px;}
html[data-theme~="dark"] .w-hero h1{color:#fff;}
.w-lead{font:400 17px/1.6 "Nunito Sans",Manrope,system-ui,sans-serif;color:var(--text-mid);margin:0;max-width:760px;}
.w-stats{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;}
.w-stat{font:600 14px/1 Inter,system-ui,sans-serif;color:var(--text-mid);background:rgba(255,255,255,.78);border:1px solid var(--border);border-radius:999px;padding:8px 13px;}
.w-stat b{color:var(--navy);} html[data-theme~="dark"] .w-stat{background:rgba(23,34,53,.85);} html[data-theme~="dark"] .w-stat b{color:#fff;}
.w-main{max-width:1120px;margin:0 auto;padding:10px 20px 48px;}
footer.w-foot{text-align:center;color:var(--muted);font-size:13.5px;padding:26px 16px 40px;border-top:1px solid var(--border);}
footer.w-foot a{color:inherit;}
.float-controls{position:fixed;bottom:24px;right:24px;display:flex;flex-direction:column;gap:10px;z-index:9999;}
.float-btn{width:44px;height:44px;border-radius:50%;border:1px solid rgba(31,56,100,.18);background:#fff;color:#1f3864;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 6px 20px rgba(15,30,46,.18);transition:transform .2s,box-shadow .2s;position:relative;}
.float-btn:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(15,30,46,.24);}
.float-btn svg{width:20px;height:20px;}
.float-tooltip{position:absolute;right:54px;top:50%;transform:translateY(-50%);white-space:nowrap;background:rgba(20,28,42,.92);color:#fff;font:600 12px/1 Inter,system-ui,sans-serif;padding:7px 10px;border-radius:8px;opacity:0;pointer-events:none;transition:opacity .2s;}
.float-btn:hover .float-tooltip{opacity:1;}
html[data-theme~="dark"] .float-btn{background:#1a2535;color:#e2b95f;border-color:rgba(255,255,255,.18);box-shadow:0 6px 20px rgba(0,0,0,.5);}
@media (max-width:600px){.w-hero .in{padding:28px 16px 24px;}.w-main{padding:6px 16px 40px;}.float-controls{bottom:16px;right:16px;}}
@media print{.site-header,.float-controls,.w-float{display:none!important;}.w-hero{background:none;}}"""

FLOAT = ('<div class="float-controls">\n  <button class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change the appearance">'
         '<span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>\n</div>')

FOOT = '<footer class="w-foot">&copy; 2026 renalcarematters.com &middot; <a href="/terms">Terms of use</a></footer>'


def shell(rel: str, meta: str, css: str, body: str, tail: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{theme_block(rel)}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta}
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/svg+xml" href="/brand/favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
{FONTS}
<style id="w-base">
{BASE_CSS}
</style>
{css}
</head>
<body>
{site_header()}
{body}
{FOOT}
{FLOAT}
{tail}
</body>
</html>
"""


SHARE_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/>'
              '<circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>')

WATCH_CSS = """<style id="w-watch">
.player{position:relative;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 10px 30px rgba(15,30,46,.18);margin-top:22px;}
.player video{display:block;width:100%;height:auto;aspect-ratio:16/9;}
.player [hidden],.row [hidden],.w-status [hidden]{display:none!important;}
.wp-sound{position:absolute;top:12px;left:12px;z-index:3;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:9px 16px 9px 13px;border-radius:999px;border:2px solid rgba(255,255,255,.9);background:rgba(8,16,30,.84);color:#fff;font:800 15px/1 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 16px rgba(0,0,0,.4);}
.wp-sound:hover{background:rgba(14,74,80,.95);}
.wp-sound svg,.wp-play-c svg{fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.wp-sound svg{width:20px;height:20px;}
.wp-play{position:absolute;inset:0;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;width:100%;margin:0;padding:0;border:0;background:rgba(5,12,24,.38);color:#fff;cursor:pointer;}
.wp-play-c{width:84px;height:84px;border-radius:50%;background:#0e4a50;border:3px solid #fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 24px rgba(0,0,0,.45);transition:transform .15s;}
.wp-play-c svg{width:36px;height:36px;fill:#fff;stroke:none;margin-left:5px;}
.wp-play:hover .wp-play-c{transform:scale(1.06);}
.wp-play-l{font:800 16px/1 Inter,system-ui,sans-serif;background:rgba(8,16,30,.84);border-radius:999px;padding:9px 16px;}
.wp-sound:focus-visible,.wp-play:focus-visible{outline:3px solid #f5c542;outline-offset:-5px;}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 6px;}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;font:700 16px Inter,system-ui,sans-serif;text-decoration:none;border-radius:999px;padding:11px 20px;border:0;cursor:pointer;}
.btn:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
.btn[disabled]{opacity:.6;cursor:progress;}
.btn-main{background:#0e4a50;color:#fff;} .btn-main:hover{background:#1A6B72;}
.btn-ghost{background:var(--card);color:var(--dteal);border:2px solid rgba(14,74,80,.35);}
html[data-theme~="dark"] .btn-ghost{border-color:rgba(143,211,216,.45);}
.btn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.btn-sm{min-height:40px;font-size:14.5px;padding:8px 16px;}
.w-msg{margin:8px 0 0;}
.w-msg-toggle{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:6px 4px;border:0;background:none;cursor:pointer;font:700 15px Inter,system-ui,sans-serif;color:var(--dteal);text-decoration:underline;text-underline-offset:3px;}
.w-msg-toggle::after{content:"";width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translate(-2px,-2px);transition:transform .15s;}
.w-msg-toggle[aria-expanded="true"]::after{transform:rotate(225deg) translate(-2px,-2px);}
.w-msg-toggle:focus-visible,.w-msg-reset:focus-visible,.w-msg textarea:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html[data-theme~="dark"] .w-msg-toggle,html[data-theme~="dark"] .w-msg-reset{color:#8fd3d8;}
.w-msg-box{margin-top:6px;padding:12px 14px;background:var(--card);border:1px solid var(--border);border-radius:12px;}
.w-msg-box[hidden]{display:none!important;}
.w-msg label{display:block;margin:0 0 6px;font:700 15px Inter,system-ui,sans-serif;color:var(--text);}
.w-msg textarea{display:block;width:100%;box-sizing:border-box;min-height:112px;padding:10px 12px;border:1px solid var(--border);border-radius:10px;background:var(--bg);color:var(--text);font:500 16px/1.5 Manrope,system-ui,sans-serif;resize:vertical;}
.w-msg-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:6px;font:600 14px Manrope,system-ui,sans-serif;color:var(--muted);}
.w-msg-reset{min-height:40px;padding:6px 4px;border:0;background:none;cursor:pointer;font:700 14.5px Inter,system-ui,sans-serif;color:var(--dteal);text-decoration:underline;text-underline-offset:3px;}
@media (prefers-reduced-motion:reduce){.w-msg-toggle::after{transition:none;}}
@media print{.w-msg{display:none!important;}}
.w-status{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0 0;font:600 15px/1.45 Manrope,system-ui,sans-serif;color:var(--text-mid);}
.w-status:empty{display:none;}
.w-status progress{width:160px;height:8px;accent-color:#1A6B72;}
.w-status .err{color:#b42318;} html[data-theme~="dark"] .w-status .err{color:#fca5a5;}
.w-guide{margin:14px 0 0;padding:12px 16px;background:var(--card);border:1px solid var(--border);border-radius:12px;font-size:15px;line-height:1.6;color:var(--text-mid);}
.w-guide b{color:var(--text);}
.w-tr{margin-top:16px;background:var(--card);border:1px solid var(--border);border-radius:12px;padding:10px 14px;}
.w-tr summary{cursor:pointer;font-weight:700;color:var(--text-mid);} .w-tr p{line-height:1.65;color:var(--text-mid);}
.more{margin:16px 0 0;font-size:15px;} .more a{font-weight:700;}
@media (max-width:600px){.player{border-radius:10px;margin-top:16px;}.wp-sound{top:8px;left:8px;font-size:14px;}.wp-play-c{width:68px;height:68px;}.wp-play-c svg{width:30px;height:30px;}
 .row .btn{flex:1 1 calc(50% - 10px);padding:11px 14px;}.row .btn-main{flex-basis:100%;}}
@media (prefers-reduced-motion:reduce){.wp-play-c{transition:none;}}
@media print{.wp-sound,.wp-play,.row,.w-status{display:none!important;}}
/* One page frame and type scale (Dec 1 2026, Dr. Rivero): a watch page is a content page, so its hero and body start at
   the site's content edge (--rc-edge from site-nav.js frameCss: 64 px at 1280, 20 px on phones) and its title uses the
   content-page h1 scale. The Videos landing page (/watch/) does not load this block and keeps the landing scale. */
.w-hero .in,.w-main{max-width:none;margin-left:0;margin-right:0;padding-left:var(--rc-edge,20px);padding-right:var(--rc-edge,20px);}
.w-hero h1{font-size:clamp(28.8px,3.24vw + 3.6px,39.6px);line-height:1.12;margin-top:0;max-width:none;}
</style>"""


SOUND_OFF = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m22 9-6 6M16 9l6 6"/></svg>')
PLAY_BIG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'
LINK_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.1 0l3-3a5 5 0 0 0-7.1-7.1l-1.2 1.2"/>'
             '<path d="M14 11a5 5 0 0 0-7.1 0l-3 3a5 5 0 0 0 7.1 7.1l1.2-1.2"/></svg>')
FILM_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.4"/>'
             '<path d="M10 9.2v5.6l4.8-2.8z"/></svg>')
DL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'

# Player and sharing (Nov 29 2026, Dr. Rivero). One script, configured by data attributes on #wp:
# - Muted inline autoplay on open, with a "Tap for sound" button while muted. Sound is turned on only by that tap
#   (a user gesture); if fewer than 15 s have played, the video restarts from the beginning so the narration is not
#   missed. A rejected play() (autoplay blocked, Low Power Mode, data saver) or a reader who prefers reduced motion,
#   has Data Saver on or uses the E-paper theme gets a large Play button instead; that tap plays with sound.
# - Share link: navigator.share({title, text, url}) with the canonical page URL and a short message (title + share
#   description), else copy the message with its link (editable under Edit message).
# - Share video: shown only where navigator.canShare({files}) accepts an MP4. The file is fetched only on that tap
#   (with progress and Cancel), kept in memory for a second share, and shared with the same message plus the page
#   link as its text, so the caption and link travel with the file. Browsers allow share() only shortly after a tap (transient activation): if the download outlives
#   it, a "Share now" button calls share() directly from its own tap.
# - Download video: a same-origin link with a download file name; nothing is fetched on page load.
WATCH_JS = r"""<script id="w-player">(function(){
var wp=document.getElementById('wp');if(!wp)return;
var v=wp.querySelector('video'),snd=wp.querySelector('.wp-sound'),pb=wp.querySelector('.wp-play');
var SRC=wp.getAttribute('data-src'),FILE=wp.getAttribute('data-file'),TITLE=wp.getAttribute('data-title'),URL_=wp.getAttribute('data-url'),SHARE_TEXT=wp.getAttribute('data-text')||TITLE;
var H=document.documentElement,mm=window.matchMedia;
var reduce=mm&&mm('(prefers-reduced-motion: reduce)').matches;
var saveData=navigator.connection&&navigator.connection.saveData;
var epaper=H.getAttribute('data-shade')==='epaper';
var started=false;
function showPlay(){v.muted=false;v.removeAttribute('muted');snd.hidden=true;pb.hidden=false;}
function syncSound(){var show=started&&v.muted&&pb.hidden;
 if(!show&&snd.hidden===false&&document.activeElement===snd){try{v.focus({preventScroll:true});}catch(e){}}
 snd.hidden=!show;}
v.addEventListener('volumechange',syncSound);
v.addEventListener('play',function(){started=true;pb.hidden=true;syncSound();});
pb.addEventListener('click',function(){pb.hidden=true;v.muted=false;v.removeAttribute('muted');
 var p=v.play();if(p&&p.catch)p.catch(function(){pb.hidden=false;});try{v.focus({preventScroll:true});}catch(e){}});
snd.addEventListener('click',function(){v.muted=false;v.removeAttribute('muted');if(v.volume===0)v.volume=1;
 if(v.currentTime<15&&!v.ended){try{v.currentTime=0;}catch(e){}}
 if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(){});}});
if(reduce||saveData||epaper){showPlay();}
else{v.muted=true;v.setAttribute('muted','');
 var p;try{p=v.play();}catch(e){p=null;}
 if(p&&p.then){p.then(function(){started=true;syncSound();},function(){showPlay();});}
 else{setTimeout(function(){if(v.paused)showPlay();},3500);}
 setTimeout(function(){if(!started&&v.paused&&pb.hidden)showPlay();},6000);}

/* sharing */
var bl=document.getElementById('w-share-link'),bf=document.getElementById('w-share-file'),st=document.getElementById('w-status');
function say(html){st.innerHTML=html||'';}
function flash(btn,msg){var l=btn.querySelector('span'),o=l.textContent;l.textContent=msg;setTimeout(function(){l.textContent=o;},2400);}
/* editable message: the viewer's edit is used only for this tap and is stored nowhere */
var ta=document.getElementById('w-msg-text'),tg=document.getElementById('w-msg-toggle'),box=document.getElementById('w-msg-box'),
 cnt=document.getElementById('w-msg-count'),rs=document.getElementById('w-msg-reset'),SUG=SHARE_TEXT+' '+URL_;
function count(){if(ta&&cnt)cnt.textContent=ta.value.length+' characters';}
function msgWithUrl(){var t=(ta?ta.value:SUG).trim();return t.indexOf(URL_)<0?(t?t+' ':'')+URL_:t;}
function msgNoUrl(){return (ta?ta.value:SUG).split(URL_).join('').replace(/\s+/g,' ').trim();}
if(ta){count();ta.addEventListener('input',count);
 tg.addEventListener('click',function(){var o=tg.getAttribute('aria-expanded')==='true';tg.setAttribute('aria-expanded',o?'false':'true');box.hidden=o;if(!o){try{ta.focus();}catch(e){}}});
 rs.addEventListener('click',function(){ta.value=SUG;count();try{ta.focus();}catch(e){}});}
function copyLink(){var m=msgWithUrl();if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(m).then(function(){flash(bl,'Message copied');},function(){prompt('Copy this message',m);});}
 else prompt('Copy this message',m);}
bl.addEventListener('click',function(){
 if(navigator.share){var d={title:TITLE,url:URL_},t=msgNoUrl();if(t)d.text=t;navigator.share(d).catch(function(e){if(e&&e.name==='AbortError')return;copyLink();});return;}
 copyLink();});
var canFiles=false;
try{canFiles=!!(navigator.share&&navigator.canShare&&window.File&&navigator.canShare({files:[new File([new Uint8Array(1)],FILE,{type:'video/mp4'})]}));}catch(e){canFiles=false;}
if(!canFiles)return;
bf.hidden=false;
var file=null,ctl=null,t0=0;
function hasActivation(){var ua=navigator.userActivation;if(ua&&typeof ua.isActive==='boolean')return ua.isActive;return Date.now()-t0<1000;}
function reset(){ctl=null;bf.disabled=false;bf.removeAttribute('aria-busy');}
function shareNowPrompt(){say('<span>The video is ready.</span> <button type="button" class="btn btn-main btn-sm" id="w-share-now">'+
 '<span>Share now</span></button>');var n=document.getElementById('w-share-now');
 n.addEventListener('click',function(){doShare(true);});try{n.focus();}catch(e){}}
function doShare(fromNow){
 navigator.share({files:[file],title:TITLE,text:msgWithUrl()}).then(function(){say('');reset();},function(e){
  reset();var n=e&&e.name;
  if(n==='AbortError'){say('');return;}
  if(n==='NotAllowedError'&&!fromNow){shareNowPrompt();return;}
  say('<span class="err">This device could not share the video file.</span> <span>Use Download video, or Share link.</span>');});}
bf.addEventListener('click',function(){
 if(ctl)return;
 t0=Date.now();
 if(file){doShare(false);return;}
 ctl=new AbortController();bf.disabled=true;bf.setAttribute('aria-busy','true');
 say('<span>Preparing the video…</span> <progress max="100" aria-label="Preparing the video"></progress>'+
  ' <button type="button" class="btn btn-ghost btn-sm" id="w-cancel"><span>Cancel</span></button>');
 var my=ctl,bar=st.querySelector('progress');
 document.getElementById('w-cancel').addEventListener('click',function(){my.abort();});
 fetch(SRC,{signal:my.signal}).then(function(r){
  if(!r.ok)throw new Error('HTTP '+r.status);
  var total=+r.headers.get('content-length')||0;
  if(!r.body||!r.body.getReader||!total)return r.blob();
  var rd=r.body.getReader(),parts=[],got=0;
  function pump(){return rd.read().then(function(x){if(x.done)return new Blob(parts,{type:'video/mp4'});
   parts.push(x.value);got+=x.value.length;if(bar)bar.value=Math.round(got*100/total);return pump();});}
  return pump();
 }).then(function(b){
  if(my.signal.aborted)return;
  file=new File([b],FILE,{type:'video/mp4'});
  if(!navigator.canShare({files:[file]})){reset();say('<span class="err">This device cannot share this video file.</span> <span>Use Download video, or Share link.</span>');return;}
  if(hasActivation()){say('<span>Opening the share sheet…</span>');doShare(false);}
  else{reset();shareNowPrompt();}
 }).catch(function(e){
  reset();
  if(e&&e.name==='AbortError'){say('<span>Cancelled.</span>');setTimeout(function(){if(!ctl)say('');},2500);return;}
  say('<span class="err">The video could not be prepared.</span> <span>Check your connection and try again, or use Download video.</span>');});
});
})();</script>"""


def upload_date(v: dict) -> str:
    """When the video file was first committed (Manila time), for VideoObject.uploadDate; today if not committed yet.
    A page that already exists keeps its date (Dec 1 2026): a rebuild for a style change, or a run in a shallow clone,
    must not re-stamp every watch page."""
    import datetime, re
    page = REPO / "watch" / f"{v['name']}.html"
    if page.exists():
        m = re.search(r'"uploadDate": "([^"]+)"', page.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    r = subprocess.run(["git", "log", "--diff-filter=A", "--format=%aI", "--", v["video"].lstrip("/")],
                       cwd=REPO, capture_output=True, text=True)
    lines = [x for x in r.stdout.split() if x]
    if not lines:
        return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0).isoformat()
    d = datetime.datetime.fromisoformat(lines[-1])
    return d.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat()


# Share description per video ("share_description"): benefit first, then the length and the audience, drawn only from
# what the video and its tool page already say. Used for og:description, twitter:description and the message that
# travels with a shared link or video. The longer "desc" stays on the page and in <meta name="description">.
SHARE = {
    "custom-curriculum": ("Build a learning plan for your team: pick Academy modules, send one link or QR code, and track completion.", "clinical heads and educators"),
    "kidney-care": ("Find dialysis, transplant and other kidney care near you, see drive times, then call before you go.", "patients, families and clinicians"),
    "atlas": ("Look up any kidney topic in 212 illustrated plates, with plain-words explanations and teaching points.", "patients, students and clinicians"),
    "physiology": ("Learn how the healthy kidney keeps the body in balance, in 13 free modules where you predict, then check.", "clinicians and students"),
    "journal-club": ("Judge a new kidney study for yourself: record your verdict before you read ours, then see how far to trust it.", "clinicians"),
    "renal-rounds": ("Practice the decisions of nephrology rounds on twelve fictional cases: commit to an answer, then compare your reasoning. A 90-second video for clinicians.", None),
    "guides": ("Find a plain-language kidney guide in English, Tagalog, Cebuano or Kapampangan, with definitions you can tap.", "patients and families"),
    "rx-check": ("Check a whole prescription for the kidney before you prescribe: reviewed doses, graded interactions and herbs.", "clinicians"),
    "lab-interpreter": ("Read a lab report against guideline targets in minutes, from a PDF or a photo, and compare visits in one flow sheet.", "clinicians"),
    "cibus": ("Scan a food's barcode, ingredients and Nutrition Facts on your phone and see what they mean for the kidneys.", "patients and clinicians"),
    "nutrition-rx": ("Turn one CKD profile into daily nutrition targets, a 7-day meal plan in 19 cuisines and a signed diet prescription.", "clinicians"),
    "kidney-kitchen": ("Cook 365 kidney-friendly recipes with a label for your plate, then plan your week and shop, in English or Tagalog.", "patients and families"),
    "nutrition-tools": ("Set a CKD patient's daily nutrition targets, then check a Filipino recipe or a food label against them.", "clinicians and dietitians"),
    "handouts": ("Find a printable handout to fill in and bring to every visit, from Filipino-kitchen food guides to emergency plans.", None),
    "epo-injection": ("Inject a prefilled EPO syringe safely at home and keep it cold.", "patients and care partners, in Taglish"),
    "insulin-injection": ("Inject insulin with a pen, and store it in Philippine heat.", "patients and care partners, in Taglish"),
    "glp1-injection": ("Use a weekly semaglutide or tirzepatide pen safely.", "people with a prescription, in Taglish"),
    "megacode-shared-monitor": ("Run a megacode with a live bedside monitor on a second screen, and change rhythms with one tap.", "dialysis teams"),
    "med-scheduler": ("Drop in a prescription, check each medicine, and get one clear timetable around meals and dialysis days, with phone alarms that last as long as the supply.", "clinicians"),
    "calculo": ("Find the right clinical calculator, see its formula and sources, and keep them working with no signal.", "clinicians"),
    "study-tools": ("Get more from every Academy module: search, Focus mode, Listen, notes, the review deck and the certificate.", "Academy learners"),
    "emergency-readiness": ("Know where to find the right emergency card, course or drill when a code, a power failure or a typhoon strikes.", "dialysis teams"),
    "disaster-drills": ("Rehearse for a typhoon, earthquake or fire with your team: a tabletop simulator, call-down timer and evacuation sheet.", "dialysis teams"),
    "paratus": ("Keep emergency quick cards, courses and drills in your pocket, working with no signal.", "dialysis teams"),
    "interaction-checker": ("Check a patient's medicines for interactions and kidney dosing, from normal function to dialysis.", "clinicians"),
    "renal-arcade": ("Thirteen free kidney-themed browser games for patients, families, the dialysis team and students. Play a little. Learn a little.", None),
    "drug-index": ("Look up any FDA Philippines-registered drug, with kidney dosing and interaction checks, even with no signal.", "clinicians"),
}


def share_desc(v: dict, dur: str) -> str:
    benefit, audience = SHARE[v["name"]]
    m, sec = (int(x) for x in dur.split(":"))
    mins = max(1, round((m * 60 + sec) / 60))
    d = benefit if audience is None else f"{benefit} A {mins}-minute video for {audience}."   # None: the sentence already names its audience
    assert len(d) <= 160, (v["name"], len(d))
    return d


# Social caption written for a promo video instead of the "<title> — <description>" message (Dec 12 2026, William).
CAPTION = {"renal-arcade": "Need a little break? The Renal Arcade has 13 free kidney-themed games for patients, families, the dialysis team, "
                           "students and doctors. No download. Play a little. Learn a little. Watch the 1-minute teaser:",
           "cibus": "Is this food safe for the kidneys? Cibus reads a food label on your phone: the barcode, the ingredients and the "
                    "Nutrition Facts, judged against the patient's own targets for one meal. Free, and it works with no signal. Watch the 2-minute explainer:"}


def share_text(v: dict, dur: str) -> str:
    """Plain-sentence message that travels with a shared video or link (no emoji, under 280 characters)."""
    if v["name"] in CAPTION:
        return CAPTION[v["name"]]
    t = f"{v['title']} \u2014 {share_desc(v, dur)} Watch on Renal Care Matters:"
    assert len(t) <= 280, (v["name"], len(t))
    return t


OG_HASH: dict = {}   # name -> 10-character content hash of the rendered share card (set in main())


def og_name(n: str) -> str:
    return f"{n}.{OG_HASH[n]}.jpg" if n in OG_HASH else f"{n}.jpg"


def finish_card(n: str) -> None:
    """Fresh cache name: images/og/watch/<n>.<hash>.jpg plus a WebP companion; older hashes and the plain name go."""
    import hashlib
    d = REPO / "images" / "og" / "watch"
    src = d / f"{n}.jpg"
    h = hashlib.sha1(src.read_bytes()).hexdigest()[:10]
    OG_HASH[n] = h
    new = d / f"{n}.{h}.jpg"
    new.write_bytes(src.read_bytes())
    src.unlink()
    Image.open(new).convert("RGB").save(d / f"{n}.{h}.webp", "WEBP", quality=82, method=6)
    for old in d.glob(f"{n}.*"):
        if re.fullmatch(re.escape(n) + r"\.[0-9a-f]{10}\.(jpg|webp)", old.name) and h not in old.name:
            old.unlink()


def watch_page(v: dict, dur: str) -> str:
    n = v["name"]
    import explainer_embed as xe
    video_src = xe.media_url(n, v["video"])
    poster_src = xe.media_url(n, "/" + v["poster"])
    caption_src = xe.media_url(n, v.get("captions", ""))
    url, img, vurl = f"{SITE}/watch/{n}", f"{SITE}/images/og/watch/{og_name(n)}", SITE + video_src
    title, desc = html.escape(v["title"]), html.escape(v["desc"])
    sdesc, stext = html.escape(share_desc(v, dur)), html.escape(share_text(v, dur))
    m, s = (int(x) for x in dur.split(":"))
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"],
          "thumbnailUrl": [img, f"{SITE}/{v['poster']}"], "contentUrl": vurl, "duration": f"PT{m}M{s}S",
          "uploadDate": upload_date(v), "url": url, "inLanguage": v.get("lang", "en"),
          "publisher": {"@type": "Organization", "name": "Renal Care Matters", "url": f"{SITE}/",
                        "logo": {"@type": "ImageObject", "url": f"{SITE}/apple-touch-icon.png"}}}
    tr_plain = transcript(v)
    if tr_plain:
        ld["transcript"] = html.unescape(tr_plain)
    jsonld = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    meta = f"""<title>{title} · Renal Care Matters</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{sdesc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}: a frame from the video with a play button">
<meta property="og:video" content="{vurl}">
<meta property="og:video:secure_url" content="{vurl}">
<meta property="og:video:type" content="video/mp4">
<meta property="og:video:width" content="1280">
<meta property="og:video:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{sdesc}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{title}: a frame from the video with a play button">
<script type="application/ld+json">{jsonld}</script>"""
    fname = f"renalcarematters-{n}-{'teaser' if v.get('kind') == 'Teaser' else 'explainer'}.mp4"
    tr = transcript(v)
    tr_block = f'<details class="w-tr"><summary>Read the transcript{" (English)" if v.get("lang") == "fil" else ""}</summary><p>{tr}</p></details>' if tr else ""
    captions = f'<track kind="captions" src="{html.escape(caption_src)}" srclang="en" label="English">' if v.get("captions") else ""
    body = f"""<section class="w-hero"><div class="in">
<div class="w-crumb"><a href="/watch/">How-to videos</a><span aria-hidden="true">›</span><span>{v.get("kind", "Cartoon explainer")}</span></div>
<span class="w-tag">Video · {dur}</span>
<h1>{title}</h1>
<p class="w-lead">{desc}</p>
</div></section>
<main class="w-main">
<div class="player" id="wp" data-src="{video_src}" data-file="{fname}" data-title="{title}" data-url="{url}" data-text="{stext}">
<button type="button" class="wp-sound" hidden aria-label="Turn on sound">{SOUND_OFF}<span>Tap for sound</span></button>
<button type="button" class="wp-play" hidden aria-label="Play the video with sound"><span class="wp-play-c">{PLAY_BIG}</span><span class="wp-play-l">Play video</span></button>
<video controls playsinline preload="metadata" controlslist="nodownload noplaybackrate" disablepictureinpicture oncontextmenu="return false" poster="{poster_src}" width="1280" height="720" aria-label="Video: {title}"><source src="{video_src}" type="video/mp4">{captions}</video>
</div>
<div class="row">
<a class="btn btn-main" href="{v["tool"]}">{html.escape(v["tool_label"])} &rarr;</a>
<button type="button" class="btn btn-ghost" id="w-share-link">{LINK_ICON}<span>Share link</span></button>
<button type="button" class="btn btn-ghost" id="w-share-file" hidden>{FILM_ICON}<span>Share video</span></button>
<a class="btn btn-ghost" id="w-dl" href="{video_src}" download="{fname}" type="video/mp4">{DL_ICON}<span>Download video</span></a>
</div>
<div class="w-msg">
<button type="button" class="w-msg-toggle" id="w-msg-toggle" aria-expanded="false" aria-controls="w-msg-box">Edit message</button>
<div class="w-msg-box" id="w-msg-box" hidden>
<label for="w-msg-text">Your message</label>
<textarea id="w-msg-text" rows="4" maxlength="600" autocomplete="off">{stext} {url}</textarea>
<div class="w-msg-foot"><span id="w-msg-count">0 characters</span><button type="button" class="w-msg-reset" id="w-msg-reset">Reset</button></div>
</div></div>
<div class="w-status" id="w-status" role="status" aria-live="polite"></div>
<p class="w-guide"><b>Sharing.</b> Share link sends this page, and people who open it can watch the video here. In Facebook, Messenger and Viber a link appears as a preview card that opens this page. Share video sends the video file itself, where your phone allows it. To have the video play in a Facebook feed, upload the file to Facebook as a video or Reel and add the link to this page in the post.</p>
{tr_block}
<p class="more"><a href="/watch/">See all the how-to videos &rarr;</a></p>
</main>"""
    tail = WATCH_JS
    return shell(f"watch/{n}.html", meta, WATCH_CSS, body, tail)


# ---------- the Videos page, /watch/ (Nov 29 2026, Dr. Rivero: "an index or landing page for all the watch pages") ----------
INDEX_CSS = """<style id="vi-css">
.w-float{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1;}
.vw-w,.vw-i{position:absolute;top:0;left:0;opacity:0;will-change:transform,opacity;}
.vw-w{font:600 16px/1 Inter,system-ui,sans-serif;white-space:nowrap;}
.vw-i svg{display:block;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}
.vw-c0{color:#1A6B72;} .vw-c1{color:#1f3864;} .vw-c2{color:#b45309;} .vw-c3{color:#6b46c1;}
html[data-theme~="dark"] .vw-c0{color:#7fd6c4;} html[data-theme~="dark"] .vw-c1{color:#c7d2fe;} html[data-theme~="dark"] .vw-c2{color:#fcd34d;} html[data-theme~="dark"] .vw-c3{color:#c4b5fd;}
.w-hero.vi-anim{background-size:240% 240%;animation:vw-shift 26s ease-in-out infinite alternate;}
@keyframes vw-shift{0%{background-position:0% 0%;}50%{background-position:85% 40%;}100%{background-position:100% 100%;}}
@keyframes vw-drift{0%{transform:translate(var(--x0),var(--y0)) rotate(var(--r));opacity:0;}12%,88%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--y1)) rotate(var(--r));opacity:0;}}
@keyframes vw-rise{0%{transform:translate(var(--x0),0) rotate(var(--r));opacity:0;}15%,80%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--rise)) rotate(var(--r2));opacity:0;}}
@media (prefers-reduced-motion:reduce){.w-hero.vi-anim{animation:none;}.vw-w,.vw-i{animation:none!important;opacity:.09;}}
.vi-group{margin:30px 0 0;}
.vi-group h2{font:800 22px/1.25 Inter,system-ui,sans-serif;margin:0 0 4px;color:var(--text);display:flex;align-items:center;gap:10px;}
.vi-group h2:before{content:"";width:5px;height:22px;border-radius:3px;background:var(--teal);}
.vi-gd{margin:0 0 14px;color:var(--muted);font-size:15px;line-height:1.5;}
.vi-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(272px,1fr));gap:16px;}
.vi-grid .xpl.vi-card{display:flex;flex-direction:column;max-width:none;margin:0;padding:0;overflow:hidden;align-items:stretch;column-gap:0;background:var(--card);border-color:var(--border);}
.vi-card .xpl-thumb{width:100%;border-radius:0;}
.vi-card .xpl-play{width:58px;height:58px;margin:-29px 0 0 -29px;}
.vi-card .xpl-play svg{width:26px;height:26px;}
.vi-card .xpl-dur{font-size:12.5px;right:8px;bottom:8px;padding:4px 7px;}
.vi-body{display:flex;flex-direction:column;gap:8px;padding:14px 16px 16px;flex:1;}
.vi-body h3{margin:0;font:800 17px/1.3 Inter,system-ui,sans-serif;color:var(--xpl-ac);}
html[data-theme~="dark"] .vi-body h3{color:var(--xpl-ac-d);}
.vi-d{margin:0;font-size:14.5px;line-height:1.55;color:var(--text-mid);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;}
.vi-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:auto;padding-top:4px;}
.vi-acts a{font:700 13.5px/1 Inter,system-ui,sans-serif;text-decoration:none;color:var(--xpl-ac);border:1.5px solid color-mix(in srgb,var(--xpl-ac) 40%,transparent);border-radius:999px;padding:8px 12px;}
html[data-theme~="dark"] .vi-acts a{color:var(--xpl-ac-d);border-color:color-mix(in srgb,var(--xpl-ac-d) 45%,transparent);}
.vi-acts a:hover{background:color-mix(in srgb,var(--xpl-ac) 8%,transparent);}
.vi-share{display:inline-flex;align-items:center;gap:6px;min-height:34px;font:700 13.5px/1 Inter,system-ui,sans-serif;color:#fff;background:var(--xpl-ac);border:0;border-radius:999px;padding:8px 13px;cursor:pointer;}
.vi-share svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.vi-share:hover{filter:brightness(1.15);} .vi-share:focus-visible,.vi-acts a:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html[data-theme~="dark"] .vi-share{background:var(--xpl-ac-d);color:#0b1220;}
.vi-note b{color:var(--text);}
.vi-note{margin:34px 0 0;padding:16px 18px;background:var(--card);border:1px solid var(--border);border-radius:12px;color:var(--text-mid);font-size:15px;line-height:1.6;}
@media (max-width:600px){.vi-grid{grid-template-columns:1fr;}}
</style>"""

SHARE_LINK_JS = r"""<script>(function(){document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.vi-share');if(!b)return;
var u=b.getAttribute('data-url'),t=b.getAttribute('data-title'),x=b.getAttribute('data-text')||t,l=b.querySelector('span');
function done(m){l.textContent=m;setTimeout(function(){l.textContent='Share link';},2400);}
function copy(){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(function(){done('Link copied');},function(){prompt('Copy this link',u);});else prompt('Copy this link',u);}
if(navigator.share){navigator.share({title:t,text:x,url:u}).catch(function(e){if(e&&e.name==='AbortError')return;copy();});return;}copy();});})();</script>"""

INDEX_JS = r"""<script>(function(){var wrap=document.querySelector('.w-float');if(!wrap)return;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var WORDS=['Listen','Highlight','Bookmark','Focus','Search','Glossary','Review deck','Certificate','Schola','Paratus','Megacode',
 'Disaster Drills','Drug Index','Dosis','Interactions','Med Scheduler','Calculo','Offline','Transcript','Watch'];
var I='<svg viewBox="0 0 24 24" width="SZ" height="SZ">';
var ICONS=['<rect x="3" y="5" width="18" height="14" rx="2.4"/><path d="M10 9.2v5.6l4.8-2.8z"/>',
 '<path d="M8 5.5v13l11-6.5z"/>','<path d="M4 9.5h16v10H4z"/><path d="m4 9.5 2.5-4h13L20 9.5M9 5.5l-1.5 4M14 5.5l-1.5 4"/>',
 '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
 '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 12h3M7 15h6M13 12h4"/>','<path d="M6 3h9l3 3v15H6z"/><path d="M9 9h6M9 13h6M9 17h4"/>'];
function rnd(a,b){return a+Math.random()*(b-a);}
var small=innerWidth<640,f=document.createDocumentFragment(),i,el,NW=small?8:15,NI=small?6:11;
for(i=0;i<NW;i++){el=document.createElement('span');el.className='vw-w vw-c'+(i%4);el.textContent=WORDS[i%WORDS.length];
 el.style.fontSize=rnd(11,21).toFixed(1)+'px';el.style.top=rnd(-2,96)+'%';var y0=rnd(-10,10);
 el.style.setProperty('--x0',rnd(-14,6)+'vw');el.style.setProperty('--x1',rnd(88,118)+'vw');el.style.setProperty('--y0',y0+'px');
 el.style.setProperty('--y1',(y0+rnd(-30,30))+'px');el.style.setProperty('--r',rnd(-6,6).toFixed(1)+'deg');el.style.setProperty('--op',rnd(.12,.26).toFixed(2));
 var d=rnd(18,36);if(!still)el.style.animation='vw-drift '+d.toFixed(1)+'s '+(-rnd(0,d)).toFixed(1)+'s linear infinite';else el.style.transform='translate('+rnd(0,85)+'vw,0)';f.appendChild(el);}
for(i=0;i<NI;i++){el=document.createElement('span');el.className='vw-i vw-c'+((i+1)%4);var sz=Math.round(rnd(18,40));
 el.innerHTML=I.replace(/SZ/g,sz)+ICONS[i%ICONS.length]+'</svg>';el.style.top='100%';var x=rnd(2,96);
 el.style.setProperty('--x0',x+'vw');el.style.setProperty('--x1',(x+rnd(-6,6))+'vw');el.style.setProperty('--rise',-rnd(320,520)+'px');
 el.style.setProperty('--r',rnd(-14,14).toFixed(0)+'deg');el.style.setProperty('--r2',rnd(-14,14).toFixed(0)+'deg');el.style.setProperty('--op',rnd(.14,.28).toFixed(2));
 var dd=rnd(14,26);if(!still)el.style.animation='vw-rise '+dd.toFixed(1)+'s '+(-rnd(0,dd)).toFixed(1)+'s ease-in-out infinite';else{el.style.top=rnd(10,80)+'%';el.style.transform='translate('+x+'vw,0)';}f.appendChild(el);}
wrap.appendChild(f);})();</script>"""


def build_index(durs: dict) -> None:
    import sys
    sys.path.insert(0, str(REPO))
    import explainer_embed as xe
    by = {v["name"]: v for v in VIDEOS if v["name"] in durs}
    groups, seen = [], set()
    for title, gd, names in GROUPS:
        ns = [n for n in names if n in by]
        seen.update(ns)
        if ns:
            groups.append((title, gd, ns))
    rest = [n for n in by if n not in seen]
    if rest:
        groups.append(("More videos", "", rest))
    secs = sum(int(m) * 60 + int(s) for m, s in (durs[n].split(":") for n in by))

    def vcard(n):
        v = by[n]
        short = xe.VIDEOS[n][1] if n in xe.VIDEOS else v["title"]
        ac, ac_d = (xe.VIDEOS[n][4], xe.VIDEOS[n][5]) if n in xe.VIDEOS else ("#0e4a50", "#8fd3d8")
        captions = f' data-xpl-captions="{html.escape(xe.media_url(n, v["captions"]))}"' if v.get("captions") else ""
        return (f'<div class="xpl vi-card" style="--xpl-ac:{ac};--xpl-ac-d:{ac_d}">'
                f'<a class="xpl-thumb" href="/watch/{n}" data-xpl-src="{xe.media_url(n, v["video"])}"{captions} data-xpl-title="{html.escape(short)}" '
                f'aria-label="Play the video: {html.escape(short)}, {durs[n]}">'
                f'<img src="{xe.media_url(n, "/" + v["poster"])}" alt="" width="1280" height="720" loading="lazy" decoding="async">'
                f'<span class="xpl-play" aria-hidden="true">{xe.PLAY_SVG}</span><span class="xpl-dur" aria-hidden="true">{durs[n]}</span></a>'
                f'<div class="vi-body"><h3>{html.escape(short)}</h3><p class="vi-d">{html.escape(v["desc"])}</p>'
                f'<div class="vi-acts"><a href="{v["tool"]}">{html.escape(v["tool_label"])} &rarr;</a>'
                f'<a href="/watch/{n}">Video page</a>'
                f'<button type="button" class="vi-share" data-url="{SITE}/watch/{n}" data-title="{html.escape(v["title"])}" data-text="{html.escape(share_text(v, durs[n]))}" '
                f'aria-label="Share the link to this video page">{xe.SHARE_SVG}<span>Share link</span></button></div></div></div>')
    body = "\n".join(
        f'<section class="vi-group" aria-labelledby="g{i}"><h2 id="g{i}">{html.escape(t)}</h2>'
        + (f'<p class="vi-gd">{html.escape(gd)}</p>' if gd else "")
        + '<div class="vi-grid">' + "".join(vcard(n) for n in ns) + "</div></section>"
        for i, (t, gd, ns) in enumerate(groups))
    index_card(REPO / "images" / "og" / "watch" / "index.jpg")
    finish_card("index")
    url, img = f"{SITE}/watch/", f"{SITE}/images/og/watch/{og_name('index')}"
    title = "How-to videos"
    desc = (f"{len(by)} short cartoon explainers for the free tools on renalcarematters.com: the Renal Care Academy, "
            "Emergency Readiness, the Drug Index and the calculators.")
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": url,
                         "mainEntity": {"@type": "ItemList", "itemListElement": [
                             {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/watch/{n}"}
                             for i, n in enumerate(n for _, _, ns in groups for n in ns)]}}).replace("</", "<\\/")
    meta = f"""<title>{title} · Renal Care Matters</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="How-to videos: frames from the cartoon explainers">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="How-to videos: frames from the cartoon explainers">
<script type="application/ld+json">{jsonld}</script>"""
    page_body = f"""<section class="w-hero vi-anim"><div class="w-float" aria-hidden="true"></div><div class="in">
<span class="w-tag">How-to videos</span>
<h1>{title.rsplit(" ", 1)[0]} <em>{title.rsplit(" ", 1)[1]}</em></h1>
<p class="w-lead">Short cartoon explainers that show how to use the free tools on this site. Tap a video to play it here. Each one also has its own page to share, and a button that opens the tool.</p>
<div class="w-stats"><span class="w-stat"><b>{len(by)}</b> videos</span><span class="w-stat"><b>{round(secs / 60)}</b> minutes in all</span><span class="w-stat">Each with a transcript</span></div>
</div></section>
<main class="w-main">
{body}
<p class="vi-note" id="sharing"><b>Sharing.</b> Share link sends the video&rsquo;s own page; in Facebook, Messenger and Viber it appears as a preview card that opens the page, where the video plays. Each video page also has Share video and Download video. To have a video play in a Facebook feed, upload the file to Facebook as a video or Reel and add the link to its page in the post.</p>
</main>"""
    page = shell("watch/index.html", meta, INDEX_CSS + "\n" + xe.CSS, page_body, xe.JS + "\n" + SHARE_LINK_JS + "\n" + INDEX_JS)
    sys.path.insert(0, str(REPO / "tools" / "watch"))   # RCM landing composition (Dec 7 2026): hero, counts, scenarios
    from landing_composition import apply as wl_apply
    page = wl_apply(page)
    from home_intro import apply as intro_apply
    page = intro_apply(page)
    from teaching_videos import apply_watch   # the YouTube teaching videos (Dec 30 2026)
    page = apply_watch(page)
    (REPO / "watch" / "index.html").write_text(page, encoding="utf-8")
    print(f"watch/index.html  ({len(by)} videos, {round(secs / 60)} min)")


def main() -> None:
    durs = {}
    for v in VIDEOS:
        mp4 = REPO / v["video"].lstrip("/")
        if not mp4.exists():
            print("skip (no video):", v["name"]); continue
        dur = duration(mp4)
        durs[v["name"]] = dur
        img = REPO / "images" / "og" / "watch" / f"{v['name']}.jpg"
        card(v, dur, img)
        finish_card(v["name"])
        img = REPO / "images" / "og" / "watch" / og_name(v["name"])
        out = REPO / "watch" / f"{v['name']}.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(watch_page(v, dur), encoding="utf-8")
        print(f"watch/{v['name']}.html  ({dur}, card {img.stat().st_size // 1000} KB)")
    build_index(durs)
    import subprocess, sys   # Nov 30 2026: hero color wash on the compositor
    subprocess.run([sys.executable, str(REPO / 'patch_hero_wash.py')], check=True)


if __name__ == "__main__":
    main()
