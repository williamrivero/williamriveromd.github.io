# Blueprint: Nephrology Nursing Module 18
# "Reliever and Per Diem Nurses: Working Safely in an Unfamiliar Unit"

Status: BUILT on branch `feature/nursing-m18-reliever` (Dec 6 2026); not pushed. Recovered Dec 6 2026 from the blueprint drafted Dec 5 2026 (chat "Audit Academy thin modules and per diem orientation"); section 9 replaced by the final decisions below.
Track: Nephrology Nursing, Module 18 (academy/nephrology-nursing)
Page: `academy/nephrology-nursing-18-reliever-per-diem-nurses.html`
Source files: `tools/nursing/content/m18.py` (base sections, Case C, base quiz 5), `m18_x.py` (Cases A and B, boundaries, infection prevention, handover, fatigue, managers, printable checklist section, quiz 10), `m18_c.py` (competencies). The three worked cases sit in these files, not in a separate `m18_c.py`, because `mNN_c.py` is the competency file in this generator.
Voice: `tools/nursing/VOICE.md` (POD-module voice), medical-teaching-standard, American English.

---

## 1. Why this module, and why now

- A colleague asked Dr. Rivero how per diem nurses should be oriented. The Academy answered only from the manager's side:
  - Head Nurse M13 (Scheduling and Attendance): the reliever pool, calling relievers in a fixed order, keeping relievers current.
  - Charge Nurse M03 (Building the Assignment): a float nurse counts only for the assignments she is signed off on.
  - SDNR M04 (Educator and Preceptor): orientation programs for new hires.
- No module spoke to the reliever nurse herself: what she must find out and confirm in an unfamiliar unit before her first connection, and what she must refuse until signed off.
- The nursing placement pre-test already states the principle: "Experience elsewhere does not tell anyone how this unit does these things." This module turns that sentence into a procedure.

**Audience.** Per diem and reliever nurses, float and pool nurses, agency nurses, nurses moonlighting from another unit, staff returning after long leave; also transferees, new hires, and the head nurses and charge nurses who orient them.

**Job of the module (stated near the top).** Most reliever shifts go smoothly. The ones that go wrong rarely fail because the nurse lacks skill. They fail because one unfamiliar detail meets a gap nobody noticed: a different machine, a different reuse label, a different escalation number. Find those differences before the first patient is connected, and work only inside what this unit has signed you off to do.

---

## 2. Learning objectives (quiz "objective" strings match these exactly)

1. Distinguish reliever, per diem, float, agency, and returning nurses, and explain why each needs unit-specific orientation regardless of experience.
2. Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.
3. Complete a pre-connection safety confirmation for an unfamiliar unit.
4. Identify tasks a reliever must decline until validated in this unit, and decline them professionally.
5. Apply infection-prevention, handover, documentation, and incident-reporting duties that do not end when the shift does.
6. Recognize fatigue risk from stacked shifts across units and apply the unit's rest rules.

---

## 3. Sections

| # | id | Title | Core content |
|---|----|-------|--------------|
| 1 | `who` | Who is a reliever? | Definitions aligned with Head Nurse M13 and Charge Nurse glossaries ("reliever pool", "float nurse", "supernumerary"). Same nurse, new system. |
| 2 | `why` | Why skilled nurses still need orientation | A good driver in a borrowed car; the picture's limit (processes, not only equipment); latent conditions line up (link the Head Nurse "one Tuesday" case). **Take-home:** "Your skill travels with you. This unit's system does not." |
| 3 | `layers` | The four layers of orientation | Table: layer, owner, what is checked, proof on file. (1) Credentialing, once. (2) Supervised orientation with a named preceptor. (3) Shift-start briefing, every shift. (4) Keeping current. |
| 4 | `confirm` | Before your first connection: the ten confirmations | 1 Machine model, alarm screens, alarm limits. 2 Water and disinfection log signed today. 3 Crash cart and your code role. 4 Isolation stations and dedicated HBV/HCV machines (DOH). 5 Dialyzer reuse labeling and checks, or single use. 6 Anticoagulation standing orders. 7 Medication policy (heparin, ESA, iron, who gives what). 8 Charting system and treatment sheet layout. 9 Escalation chain with working numbers: charge nurse, POD, attending nephrologist. 10 Assignment matched to sign-offs. **Take-home:** "If you cannot answer one of the ten, ask before you connect, not during the alarm." |
| 5 | `boundaries` | What you decline until you are signed off here | Catheter and exit-site care, first cannulation of a new AVF/AVG, isolation patients, charge duty, unfamiliar modalities (HDF, CRRT, SLED). Script: "I'm not yet signed off for catheter care in this unit. Can it go to ___, and can I be checked on it next shift?" The charge nurse reassigns; the head nurse arranges the sign-off. |
| 6 | `ipc` | Infection prevention across units | Carry nothing between units; hepatitis B documentation; follow this unit's isolation logic; hand hygiene moments. |
| 7 | `handover` | Handover, documentation, and incidents when you leave | SBAR to a named nurse; complete charting; report incidents and near misses before leaving for another job. **Take-home:** "The shift ends when the handover is signed, not when the clock says." |
| 8 | `fatigue` | Stacked shifts and rest | Relievers who string shifts across units; quick returns (link Head Nurse M13); declaring fatigue is a safety act. |
| 9 | `unit` | For head and charge nurses: a reliever program that works | Live list, unit-filled checklist, pair on day one, sign-offs on file, debrief. Cross-links to Head Nurse M13, Charge Nurse M03, SDNR M04. |

Built order: who, why, evidence, layers, confirm, Case A, boundaries, Case B, ipc, handover, fatigue, unit, printable checklist, then Case C (the module's base case).

---

## 4. Worked cases (all invented, labeled as such)

- **Case A, the unfamiliar alarm.** Hour two: reliever Ms. Joanna Dizon, used to another machine model, meets an alarm she does not recognize. What she should have confirmed at 6:00; what she does now (assess the patient, stop the pump and clamp per protocol if danger, call the charge nurse, never silence and guess); how the unit closes the gap.
- **Case B, the new fistula.** The assignment gives the reliever a first cannulation of a six-week-old AVF. She declines using the script; the charge nurse reassigns; the head nurse books her sign-off.
- **Case C, leaving for the next job.** At 13:50 the reliever has a 14:30 shift elsewhere. A patient had a hypotensive episode and a missed heparin dose was found. She completes SBAR handover, charting, and the incident report before leaving. A contrast case shows what follows when she does not.

Clinical values in the cases are illustrative only and never presented as targets (VOICE.md).

---

## 5. Tools

- **Printable Reliever Orientation Checklist** (A4, two pages): credentials, the ten confirmations, paired shifts, sign-off columns (skill, date, validator), "next shift due by" box. Every field blank for the unit. Built on the existing companion-handout template (`downloads/_companion-style.css`, rendered by `build_companion_pdfs.py`); no new template. Credited to renalcarematters.com only.
- Link to the existing Emergency Quick Cards.

---

## 6. Evidence (verified on PubMed, Dec 5 2026; observational, US hospitals, not dialysis units)

- Aiken LH, Shang J, Xue Y, Sloane DM. Hospital use of agency-employed supplemental nurses and patient mortality and failure to rescue. *Health Serv Res.* 2013;48(3):931-948. https://doi.org/10.1111/1475-6773.12018 . Cross-sectional; 40,356 nurses, 665 hospitals, about 1.3 million patients; the apparent link disappeared once work environment was accounted for.
- Bae SH, Mark B, Fried B. Use of temporary nurses and nurse and patient safety outcomes in acute care hospital units. *Health Care Manage Rev.* 2010;35(4):333-344. https://doi.org/10.1097/HMR.0b013e3181dac01c . 4,954 RNs on 277 units; more falls and back injuries above 15% external temporary hours, fewer medication errors at 5-15%; associations only.
- Bae SH, Brewer CS, Kelly M, Spencer A. Use of temporary nursing staff and nosocomial infections in intensive care units. *J Clin Nurs.* 2015;24(7-8):980-990. https://doi.org/10.1111/jocn.12718 . Retrospective, 12 ICUs; temporary staff not associated with CLABSI or VAP; perceived staffing adequacy was.

**Evidence sentence:** "Studies in US hospitals are observational and mixed. They suggest that harm comes less from the reliever than from a unit that does not orient or support her. No study has tested a reliever orientation program in dialysis units."

---

## 7. Quiz bank

15 items: base 5 in `m18.py` plus 10 in `m18_x.py`; random draw of 5 per page load as in the other modules. Each item maps to one objective and has exactly one correct answer. At least 4 are scenario stems.

---

## 8. Integration checklist

- Hub `academy/nephrology-nursing.html`: "Working in a new unit" note with the recommended reliever path (placement pre-test, then M18, then the always-required modules).
- Placement pre-test: M18 added to the always-required list in `data/academy-placement.json` (category "orient").
- Cross-links: Head Nurse M13, Charge Nurse M03, SDNR M04 now link to M18; M18 links back.
- Schola offline track, Personal Study Record, review deck, Academy search (Pagefind), "Updated since you read it" flags: through the normal rebuild and the site workflow. Never hand-edit `academy/*.html`.
- Images: prompt pack `GPT-IMAGE-PROMPTS-ADDENDUM-M18.md` and `image-prompts-addendum5-manifest.json` (hero, four-layer figure, ten-confirmations figure, share card, tile). Not generated.
- What's new entry on `/updates` (draft below) when it goes live.

---

## 9. Decisions (Dec 6 2026)

1. **Placement:** Module 18 of Nephrology Nursing (not Special Dialysis Nurse Roles).
2. **Title, exactly:** "Reliever and Per Diem Nurses: Working Safely in an Unfamiliar Unit".
3. **Credential minimum a unit verifies before the first shift:** valid PRC RN license; recognized hemodialysis nurse training (worded generically, no specific certifications named); BLS, ACLS per unit policy; hepatitis B status and serologies per current DOH dialysis-facility licensing standards; file opened in the unit competency record.
4. **Supervised orientation:** two paired shifts with a named preceptor before working alone.
5. **Currency:** at least one shift every 3 months to stay on the reliever list; re-orientation after 3 months with no shift (one paired shift on return); any new machine model triggers re-orientation; sign-offs rechecked yearly. The two 3-month thresholds coincide, and the text says so.
6. **Scope:** clinical safety only. No pay, contracts, agency terms, or labor-law content.

---

## 10. Draft "What's new" entry (`data/site-updates.json`, not yet added; set the date on go-live)

```json
{
  "date": "2026-12-XX",
  "tag": "New",
  "title": "New nursing module: Reliever and Per Diem Nurses",
  "text": "Nephrology Nursing Module 18 helps reliever, per diem, float, and returning nurses work safely in an unfamiliar unit: the four layers of orientation, ten confirmations before the first connection, what to decline until signed off, and handover before you leave. It includes a printable orientation checklist for units to fill in.",
  "link": "/academy/nephrology-nursing-18-reliever-per-diem-nurses"
}
```
