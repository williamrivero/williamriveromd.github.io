# Physiology-first figures

Template review, December 5, 2026. **FLOW only until Dr. Rivero approves.**
This figure system is separate from the result-focused visual abstracts. The
user's physiology brief governs its Inter-only typography and certainty tiers.

Run from the repository root:

```sh
npm ci --prefix tools/journal_club
python3 tools/journal_club/render_physiology_figures.py
python3 tools/journal_club/render_physiology_figures.py --check
```

Python uses the existing Pillow and BeautifulSoup dependencies. The renderer
reuses bundled Inter measurements from `render_editorial_abstracts.py`, embeds
Inter in both SVGs, and rasterizes with the same pinned resvg dependency. It
never calls an image-generation service or reads journal figures.

`flow.json` contains content, evidence type, source sentences, stage membership,
and abbreviations. No entry-specific styling is allowed. Text is measured and
wrapped using the bundled font. Desktop: 1600 px; phone: 720 px, one reading
column. Native PNG, WebP and JPEG companions plus an 800 px desktop WebP are
written to `images/journal-club/physiology/`; hashes are in `manifest.json`.

The exact FLOW page is read with `git show` from its pinned commit, without
checking out or editing its branch. Fetch `origin/jc/flow-incretins-20261204` if
that commit is unavailable in a new clone. Source sentences are validated before
rendering, and `flow-ledger.md` records every node and its evidence. Human review
still decides whether each paraphrase and evidence tier is justified.

Evidence type and editorial certainty are distinct. Teal solid nodes explicitly
say “Shown in trials”; amber solid nodes say “Measured surrogate”; gray dashed
nodes say “Proposed kidney pathway.” All connecting arrows are dashed because
FLOW did not establish mediation. Established glucose/appetite pharmacology is
not being downgraded; its proposed contribution to kidney benefit is uncertain.
Observational entries must use the association tier and an association subtitle;
the validator rejects “Shown in trials” in observational configurations.

The generated noindex preview is `/previews/jc-physiology-flow.html`. It contains
the FLOW source physiology section, inserting `figure.jc-fig.jc-physio` after its
first paragraph. It uses the existing lightbox script and `finalize.py`'s full
lightbox CSS, SVG lightbox source, caption, abbreviation list, downloads, and
hash-versioned image URLs. It does not add FLOW to the Journal Club listing or
import changes from that active branch. The actual appraisal will receive the
same figure markup only after it reaches main and the template is approved.

After approval, extend the content data and shared renderer, about eight entries
per batch. Preserve each source ledger. Keep the lorundrostat aldosterone figure
unless a reviewed replacement fully covers it. No other study was rendered in
this template pass.
