#!/usr/bin/env python3
"""Put a "Study tools in every module" section on the Academy landing page (academy/index.html).

Dr. Rivero (Nov 27 2026): learners need instructions on the landing page for the tools inside the modules: the reader
(Listen, Figure slideshow), highlights and notes, bookmarks, resume, offline use (Schola) and printing.

The section sits between "Ways to use the Academy" (#use) and "Tracks" (#tracks), between STUDY-TOOLS markers, with a
"Study tools" nav pill after "Ways to use it". Idempotent: the block is replaced on every run. publish_academy.py runs it.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import explainer_embed  # noqa: E402  (cartoon explainer card + lightbox, Nov 29 2026)
PAGE = ROOT / "academy" / "index.html"
START, END = "<!-- STUDY-TOOLS-START -->", "<!-- STUDY-TOOLS-END -->"
PILL = '<a class="nav-pill" href="#tools">Study tools</a>'

CARDS = [
    ("Review deck",
     "Every self-assessment question you miss is copied to your <a href=\"review-deck.html\">review deck</a>. It comes back "
     "tomorrow, then after 3, 7, 14 and 30 days, until you answer it right five times in a row. A <strong>shift drill</strong> "
     "of five questions takes about three minutes. When anything is due, a card on this page reminds you."),
    ("Interactive cases",
     "Some modules have an <strong>Interactive case</strong>: a shift you work through one decision at a time while a bedside "
     "monitor responds. Each choice explains why it is, or is not, the best move. Your best score stays on this device."),
    ("Preceptor sign-off on your phone",
     "Every skills checklist can be completed on your phone. Hand it to your preceptor, who taps "
     "<strong>Preceptor: start sign-off</strong>, enters their initials and the date, and taps a rating for each step. "
     "Each tap is stamped with those initials and that date. Once every critical step passes, the preceptor signs the "
     "checklist off. You can then print the record or share it as text. The module and its trainer page show the same record. "
     "It is saved on this device only. Your unit&rsquo;s competency form is the authority."),
    ("Tap a term to see what it means",
     "Words and abbreviations from the module&rsquo;s glossary have a dotted underline the first time they appear in each "
     "section. Tap one to see its meaning without leaving the paragraph, then tap <strong>See in glossary</strong> to open "
     "the full glossary at that term."),
    ("Search the whole Academy",
     "Tap <strong>Search</strong> at the start of the section bar on any Academy page, the search field on this page, or "
     "press <strong>/</strong> on a keyboard. It searches every track, module, trainer page and emergency card, opens the "
     "exact section, and narrows by track or by kind of page. Once Schola has saved the Academy it works with no signal."),
    ("Listen to a module",
     "Tap <strong>Listen to this module</strong> under the module title. A player opens at the bottom of the screen and reads "
     "the module aloud, highlighting the sentence it is reading. Use the buttons to go to the previous or next "
     "section, change the speed, choose the voice, or close it. Hover over a button, or tap it, to see what it does. "
     "Come back later and tap <strong>Resume listening</strong> to continue where you stopped, or <strong>Start from the "
     "beginning</strong>."),
    ("Choose a voice",
     "Two natural voices are offered, Lessac (female) and Ryan (male). The first time, the site asks to download one "
     "(about 90 MB, once; use Wi-Fi). After that it works without a signal. Tap Cancel to keep playback paused. Only Lessac and Ryan are used; "
     "if a voice cannot load, playback pauses so you can retry. Medical words are said with the site's pronunciation dictionary, which includes data from the "
     "<a href=\"https://github.com/team-telnyx/medical-pronunciation-dictionary\" rel=\"noopener\">Telnyx Medical "
     "Pronunciation Dictionary</a> (<a href=\"https://creativecommons.org/licenses/by/4.0/\" rel=\"noopener\">CC BY 4.0</a>)."),
    ("Figures while listening",
     "When the reader reaches a figure, it opens the image full screen and reads its description while you look, then "
     "closes it and reads on. To skip the pictures, tap the picture button in the player to turn this off."),
    ("Figure slideshow",
     "Tap <strong>Figure slideshow</strong> under the module title to step through just the figures: each description is read "
     "aloud while its image is shown full screen. A quick visual review before a quiz or a shift."),
    ("Highlights and notes",
     "Select any text, then pick a highlight color or tap <strong>Note</strong> to write your own. The orange pen button at the "
     "bottom left lists everything you marked in the module, and lets you export, print or back up your notes."),
    ("Bookmarks",
     "Tap the ribbon beside a section title to bookmark it. Your bookmarks are listed under the orange pen button, "
     "with your notes."),
    ("Pick up where you left off",
     "Each module remembers how far you read. Reopen it and tap <strong>Pick up where you left off</strong>. On this page, and "
     "on each track page, <strong>Continue</strong> takes you back to the last module you were reading."),
    ("Study offline with Schola",
     "Schola is the Academy as an app. Open the <a href=\"#schola\">Schola</a> tab on the left edge of this page (on a "
     "phone, the book button above the orange pen) to install it and save one track, or all of them, for reading with no signal. On an iPhone or iPad, add Schola to "
     "the Home Screen first, then save tracks from inside the app."),
    ("Light, Dim, Dark and E-paper",
     "The round button at the bottom right changes how the page looks. Each tap moves to the next setting: "
     "<strong>Auto</strong>, <strong>Light</strong>, <strong>Dim</strong> (soft charcoal for evening reading), "
     "<strong>Dark</strong> (for night or a dark room) and <strong>E-paper</strong> (muted colors and no animation, "
     "for e-ink readers, bright sun or eyes that tire easily). Auto follows your device's dark setting, or else the "
     "time of day: Light by day, Dim in the evening, Dark late at night. Your choice is remembered on every page."),
    ("Print a module",
     "Open the orange pen button and tap <strong>Print this module</strong> (or <strong>Print my notes</strong>). In the installed Schola "
     "app, use <strong>Print</strong> in the bottom bar."),
]

SAFETY = ("<b>Listening while driving?</b> Start the module and choose the voice before you set off; the player keeps "
          "going from section to section without a tap. On an iPhone or iPad the natural voice keeps reading with the "
          "screen locked. The self-assessment quiz at the end needs the screen, so do it when it is safe.")
PRIVACY = ("Your notes, highlights, bookmarks, reading place and saved tracks stay on your own device. There is no "
           "account and nothing is sent anywhere. They do not move to another phone or computer; use <b>Back up "
           "all</b> under the orange pen button to keep a copy.")


HX_START, HX_END = "<!-- ACADEMY-HERO-EXPLAINER-START -->", "<!-- ACADEMY-HERO-EXPLAINER-END -->"


def block():
    cards = "\n".join(f'<div class="tc-card"><b>{t}</b>{d}</div>' for t, d in CARDS)
    return f"""{START}
<section class="section" id="tools">
  <div class="section-tag">Study tools</div>
  <h2>Study tools in every module</h2>
  <p>Every module has the same tools for reading, listening and studying. The short video at the top of this page walks through a module from start to finish and shows each tool where you will find it; the cards below describe them one by one.</p>
<style id="tc-viz-acc-css">details.tc-viz-acc>summary{{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0;}}
details.tc-viz-acc>summary::-webkit-details-marker{{display:none;}}
details.tc-viz-acc>summary::after{{content:"";width:9px;height:9px;flex:none;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translateY(-2px);transition:transform .2s;}}
details.tc-viz-acc[open]>summary::after{{transform:rotate(-135deg) translateY(-2px);}}
details.tc-viz-acc[open]>summary{{margin-bottom:10px;}}
details.tc-viz-acc>summary:focus-visible{{outline:2px solid var(--teal);outline-offset:4px;border-radius:4px;}}
@media (prefers-reduced-motion:reduce){{details.tc-viz-acc>summary::after{{transition:none;}}}}</style>
<details class="tc-viz tc-viz-acc" aria-label="Study tools in every module"><summary class="tc-viz-title">The tools at a glance</summary><div class="tc-cards tc-two">
{cards}
</div></details>
<div class="alert alert-amber"><div class="alert-icon">🚗</div><div class="alert-body"><p>{SAFETY}</p></div></div>
<p>{PRIVACY}</p>
</section>
{END}"""


def main():
    s = PAGE.read_text(encoding="utf-8")
    t = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    anchor = '<section class="section" id="tracks">'
    if anchor not in t:
        print("apply_study_tools: #tracks section not found; nothing done", file=sys.stderr)
        return
    t = t.replace(anchor, block() + "\n" + anchor, 1)
    # The explainer card sits in the hero, under its buttons (William, Dec 8 2026).
    t = re.sub(re.escape(HX_START) + r".*?" + re.escape(HX_END) + r"\n?", "", t, flags=re.S)
    m = re.search(r'<div class="rca-actions">.*?</div>\n?', t, re.S)
    if m:
        hx = HX_START + "\n" + explainer_embed.embed("study-tools", "tools-explainer") + "\n" + HX_END + "\n"
        j = m.end() if m.group(0).endswith("\n") else m.end()
        t = t[:j] + ("" if t[j - 1] == "\n" else "\n") + hx + t[j:]
    if PILL not in t:
        t = t.replace('<a class="nav-pill" href="#use">Ways to use it</a>',
                      '<a class="nav-pill" href="#use">Ways to use it</a>\n' + PILL, 1)
    if t != s:
        PAGE.write_text(t, encoding="utf-8")
        print("apply_study_tools: Study tools section written to academy/index.html")
    else:
        print("apply_study_tools: up to date")


if __name__ == "__main__":
    main()
