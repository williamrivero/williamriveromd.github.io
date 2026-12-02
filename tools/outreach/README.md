# Private facility outreach letters

This is an offline pipeline. It never sends email or modifies Finder data.

## Build

From the repository root, with Python 3.9+:

```sh
python3 -m venv /tmp/outreach-venv
/tmp/outreach-venv/bin/pip install -r tools/outreach/requirements.txt
/tmp/outreach-venv/bin/python tools/outreach/make_letters.py
/tmp/outreach-venv/bin/python tools/outreach/verify_qr.py work/outreach
```

WeasyPrint needs the same native Pango dependencies as the site's existing PDF
pipeline. QR verification also needs `pdftoppm` and `pdftotext` on PATH. On Homebrew macOS, prefix the generator command with `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` if the existing libraries are not found. No Chrome is used.
Dependencies are installed only in the temporary venv, never system-wide.

Default output: `work/outreach/`, since the task sandbox cannot write Downloads.
On a host with access, use:

```sh
/tmp/outreach-venv/bin/python tools/outreach/make_letters.py --out "$HOME/Downloads/Dialysis Locator/preview/2026-12-03-prelaunch/outreach"
```

`--data kidney-care/data/fdc.<hash>.json` selects a specific built snapshot.
Without it, exactly one matching file must exist. The built `c` array already
contains stable IDs and applied location overrides from
`tools/locator/build_locator_data.py`. The pipeline does not rebuild or write
CSV sources, overrides, ID maps, or any locator assets. It reads the source once
and records its SHA-256 in `manifest.json` so concurrent data rebuilds cannot
change a partially generated batch. It does not include the separate `z` array
of contracted PD/transplant facilities: the requested batch is the accredited
freestanding HD clinic list. Names and place labels retain their source spelling.

Precise means exactly `building` or `facility`; all other precision values,
including `street`, are approximate. Records sort by stable center ID. Samples
are the first eligible ID in each class (town uses municipality precision). Missing sample classes and duplicate
IDs fail the build. Every letter must render to exactly one A4 page or generation
stops. The precise sample thanks the center and requests corrections only.

## Template and house style

`letter.template` is HTML stored with a non-HTML extension to prevent publication.
It imports the actual companion stylesheet text from
`downloads/_companion-style.css` and its `_companion-links.css` partial, retaining
the shared Segoe UI/Arial body and Inter/Nunito Sans header font stacks, current mint/teal/navy/gold palette, top strip,
masthead, QR link panel, and footer. Letter-specific typography and spacing are
larger for correspondence. This is the same Chrome-free WeasyPrint tooling used
by `build_companion_pdfs.py`; `build_fillable_pdf.py` adds pypdf form fields to
that tooling, which these letters do not need. The patient handout index is built
by `tools/handouts/build_handouts_index.py` and points at these downloadable PDFs.
The measured-pagination engine at `docs/handouts/engine/build.py` also uses the same shared CSS and WeasyPrint, with footer-overlap checks. No personal contact details or officials' names are added to the letter copy.

`sample-precise.pdf`, `sample-barangay.pdf`, and `sample-town.pdf` are standalone
one-page samples. `approximate-clinics.pdf` contains all approximate clinics;
`index.csv` maps center ID, name, city, province, precision to one-based batch
page numbers. `manifest.json` records counts, source hash, and sample IDs.

QR codes use error correction M, a four-module white quiet zone, and a 34 mm
square including the quiet zone. The visible URL is also printed. Verification
rasterizes full PDF pages at 180 dpi and decodes them with OpenCV, comparing the
result to the CSV's expected center URL. It checks at least ten distributed
batch pages (first and last included), the longest-name letter, and all three
samples. All batch pages also pass A4 size, center-ID and required-text checks, plus PDF text bounding-box checks for margins and footer clearance. Results are saved in `qr-verification.json`.

For fixed input, template, shared styles, fonts, and dependency versions,
selection, ordering and PDF output are deterministic (no generation timestamps;
fixed SOURCE_DATE_EPOCH). Pin the environment when reproducing bytes across hosts.

## Publication boundary

The configured Cloudflare build is `python3 tools/deploy/cf_build.py`, output
`_site`. It reads tracked files with `git ls-files` and applies `served()` before
copying. **tools/ is not excluded wholesale:** `.html` files under tools/ are
explicitly allowed. Our `.py`, `.template`, `.txt`, and `.md` sources are rejected.
`work/` is excluded wholesale, including PDFs, JSON, CSV, and PNG outputs. Downloads
is outside the repository. The generator checks all its source and output paths
against `served()` and refuses allowed publication paths. Do not place HTML
previews under tools/. No site build is invoked by this pipeline.
