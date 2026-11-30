# "How to use the Journal Club": shot list (draft, not rendered)

Female guide in teal scrubs, Piper "Lessac" voice, same pipeline and parts as `physiology/` and `atlas/`
(part_head + part_guide + part_caption + part_helpers + part_scenes + tail.js). One line of `script.txt` per scene,
11 scenes, about 377 words: roughly 2 min 20 s with the usual 0.5 s / 0.8 s padding (trim scenes 7 to 9 if it must be
under 2 minutes). Mock screens show the real Journal Club UI only, drawn from screenshots of the live pages; use
placeholder bars for long prose and never invent numbers, verdicts or citations. Watermark "© renalcarematters.com".

| # | Line (script.txt) | Screen | Actions timed to the words (`tw('...')`) |
|---|---|---|---|
| 1 | Welcome ... in the Philippines. | Landing hero: "Journal Club" title, tagline, drifting appraisal words, the three stat chips. Guide at left. | Title fades in; on "how far to trust it" the chip "8 appraisals" pulses. |
| 2 | The Journal Club sits in the menu ... updated. | Desktop menu bar, BROADEN open: Guides card, then Journal Club card with its pills (Latest appraisals, Appraise it yourself, How we appraise, Verdict labels). | Cursor opens BROADEN on "Broaden"; Journal Club card outlined on "next to the Guides". Cut to an appraisal's "What we changed on the site" list on "lists the guides". |
| 3 | Start with the checklist ... results. | Landing section "Before you use a study in practice" (#appraise): the four numbered blocks, the bias card. | Each block highlights on "Can I believe it?", "What did it show?", "Does it apply", "check your own biases"; the "Print the checklist" button shown, not pressed. |
| 4 | Every appraisal opens ... before you read ours. | Top of an appraisal (use Explore-CKD): hero, verdict badge blurred or covered with a sticky note "decide first", then the "Appraise it first" box. | Arrow to the DOI link on "Open the paper"; box glows on "record your own verdict". |
| 5 | Pick one of the labels ... nothing is sent. | The recorder form: Your verdict chips, Your certainty chips, the reason field, Save my verdict, "Saved on this device only. Nothing is sent." | Tap "Promising, not ready" on "Pick one"; tap "Low" on "certainty"; type a short reason; tap Save on "Save my verdict"; small lock icon on "nothing is sent". |
| 6 | Then compare ... more than the label. | The comparison panel: You / This appraisal columns, certainty list read from the page, the note line, Change my verdict / Hide / Delete. | Columns slide in on "beside ours"; certainty rows tick in on "each outcome"; the note line underlines on "The reasons matter more". |
| 7 | Five labels ... a retraction. | The five verdict badges as on the landing "What the labels mean" cards (green, blue, amber, violet, red). | Each badge enlarges on its name; keep the landing card wording, nothing new. |
| 8 | Each appraisal reads in the same order ... any part. | Scrolling appraisal: Bottom line box, In plain words box, The question table, Physiology first, Results table, How far to trust it (strengths / limitations / certainty table), What it means in the Philippines. Then the pill row under the title. | Section titles flash in order with the words; on "row of buttons" a pill (e.g. Trust) is tapped and the page jumps. |
| 9 | Tap an underlined term ... every appraisal. | 9a: dotted underline on "SGLT2" and its tap card. 9b: selection toolbar (four colors + Note), then the ribbon on a section title. 9c: "Listen to this appraisal" and the bottom player. 9d: Focus mode with the slim top bar. 9e: Search dialog with "hyperkalemia" and a result with section links. | Four quick cuts, one per clause; each UI element appears on its words. |
| 10 | At the end, What we changed ... with the date. | The "What we changed on the site" cards with "Planned" and "Done · Nov 30, 2026" chips. | Chips pulse on "planned" and "done". |
| 11 | The Journal Club is for learning ... dot com. | Guide centered; small menu path card: Broaden > Journal Club; site address. | Fade to the end card. |

After rendering: `videos/academy/journal-club-explainer.mp4` + poster `.jpg`, add to `VIDEOS` in `explainer_embed.py` and a
group in `tools/academy/explainers/build_watch_pages.py` (watch page /watch/journal-club), then embed the card on the
landing page (for example under the hero search field). The scenes show patient-facing wording ("never replaces your
own doctor's advice"), so Dr. Rivero should hear the final cut before it goes live.
