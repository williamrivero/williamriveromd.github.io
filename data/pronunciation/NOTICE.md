# Pronunciation dictionary: sources and licenses

`data/pronunciation-lexicon.json` (and the copy bundled into the Listen player, `assets/academy-listen.<hash>.js` and
`assets/journal-club-listen.<hash>.js`) combines two sources:

1. **House entries** (`data/pronunciation-house.json`): written for renalcarematters.com, December 4, 2026 onward.
   © 2026 renalcarematters.com.

2. **Telnyx Medical Pronunciation Dictionary**: https://github.com/team-telnyx/medical-pronunciation-dictionary
   Copyright (c) 2026 Telnyx, Inc. Licensed under the Creative Commons Attribution 4.0 International License
   (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/ (full notice: `LICENSE-DATA.txt` in this folder).
   The file `telnyx-medical-pronunciations.csv` here is `providers/generic/medical-pronunciations.csv` from that
   repository, unmodified.

   **Changes made** (by `tools/tts/build_lexicon.py`): only drug, clinical and anatomical terms that appear on
   renalcarematters.com are used (no acronyms); the IPA is converted to espeak-ng conventions (stress placed before the
   vowel, American length marks, r-colored vowels) and used only where the site's natural voices would otherwise say
   the word differently; respellings are lowercased and used only for entries Telnyx measured as helping; some entries
   were left out after review (listed in `TELNYX_SKIP` in the build script); house entries replace Telnyx entries for
   the same word. Telnyx does not endorse this site or this use.

`espeak-cache.json` records what the espeak-ng phonemizer (used by the Piper natural voices) says for each word, so the
build can tell where a correction is needed without espeak-ng installed. Generated; do not edit.
