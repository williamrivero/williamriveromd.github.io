"""Build the Listen pronunciation dictionary (Dec 4 2026, Dr. Rivero: "syncope" was read wrong; he asked for a medical
pronunciation dictionary so the voices say medical words correctly).

Inputs
  data/pronunciation-house.json                    hand-curated entries (edit this); house entries always win
  data/pronunciation/telnyx-medical-pronunciations.csv
                                                   Telnyx open medical pronunciation dictionary (CC BY 4.0, vendored
                                                   unmodified; see data/pronunciation/NOTICE.md)
  data/pronunciation/espeak-cache.json             what espeak-ng (the phonemizer of the natural Piper voices) says for
                                                   each word, so the build knows where a correction is needed; refreshed
                                                   automatically when the piper-tts Python package is installed
                                                   (pip install piper-tts), else the cached answers are used
Output
  data/pronunciation-lexicon.json                  the merged dictionary (generated; never hand-edit). The Listen builds
                                                   bundle it into the player script (tools/tts/lexicon.py).

Per entry and engine
  device voices (Web Speech): "say" (a lowercase respelling, e.g. "sing-kuh-pee") when given; else unchanged.
  natural voices (Piper):     "ipa" (espeak-ng style IPA) when espeak-ng would say the word differently; else the "say"
                              text when it phonemizes differently from the word; else unchanged (espeak is already right,
                              and a respelling could only make it worse).
  "device": false / "piper": false turn one engine off; "device": "text" / "piper": "text" override it.

Telnyx entries imported: categories drug, clinical, anatomical (never "acronym": their expansions clash with the site,
e.g. PD = Parkinson disease, HD = Huntington disease) that appear on the site (guides/, academy/, journal-club/).
Their IPA is converted to espeak-ng conventions and used for Piper where espeak differs. Their respelling is used for
device voices only when Telnyx measured that it HELPS (their audit found many respellings made a good voice worse).

    python3 tools/tts/build_lexicon.py            # rebuild data/pronunciation-lexicon.json
    python3 tools/tts/build_lexicon.py --check    # exit 1 if the output is stale
    python3 tools/tts/build_lexicon.py --report   # list every entry and what each engine will say
Then run python3 tools/academy/apply_listen.py && python3 tools/journal_club/apply_study_tools.py.
"""
import csv, html, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOUSE = ROOT / "data" / "pronunciation-house.json"
OUT = ROOT / "data" / "pronunciation-lexicon.json"
PRON = ROOT / "data" / "pronunciation"
TELNYX = PRON / "telnyx-medical-pronunciations.csv"
CACHE = PRON / "espeak-cache.json"
SCAN_DIRS = ("guides", "academy", "journal-club")

# Telnyx entries left out after review (Dec 4 2026): the IPA has two primary stresses or a stress Claude could not
# confirm against a standard American source. Listed for Dr. Rivero's review in the report, not used.
TELNYX_SKIP = {
    "levetiracetam", "ketorolac", "chlorpheniramine", "phenazopyridine", "goserelin", "oxaliplatin", "saxagliptin",
    "terazosin", "doxazosin", "evolocumab", "amoxicillin", "simvastatin", "azithromycin", "lipitor", "senna",
    # Telnyx IPA disagrees with its own respelling or with the usual American stress (house entries cover the drugs)
    "vancomycin", "valacyclovir", "acetaminophen", "gabapentin", "amiodarone", "ifosfamide", "leaflet", "theophylline",
    "celecoxib", "repaglinide", "meropenem", "ertapenem", "imipenem", "esomeprazole", "benralizumab", "mepolizumab",
    "ipilimumab", "prolapse", "petechiae", "clonidine", "ramipril", "eczema", "dissection",
}

VOWELS = "aeiouæɑɒɔəɚɛɜɝɪʊʌᵻɐɨy"


# ── IPA in espeak-ng conventions (what the Piper voices were trained on) ──────────────────────────────────────────
def to_espeak(ipa):
    s = unicodedata.normalize("NFC", ipa).strip().strip("/[]")
    s = re.sub(r"\s+", " ", s.replace(".", "")).replace("ʧ", "tʃ").replace("ʤ", "dʒ").replace("g", "ɡ").replace("'", "ˈ")
    s = s.replace("oɪ", "ɔɪ").replace("ɝː", "ɜː").replace("ɝ", "ɜː").replace("ɒ", "ɑ")
    s = re.sub(r"ɜ(?!ː)", "ɜː", s)
    s = re.sub(r"ɑ(?!ː)", "ɑː", s)
    s = re.sub(r"ɔ(?![ːɪ])", "ɔː", s)
    s = re.sub(r"e(?!ɪ)", "ɛ", s)
    s = re.sub(r"o(?!ʊ)", "oʊ", s)
    # r-colored vowels: "ər" + consonant/end -> ɚ, + vowel -> ɚɹ; "ɜːr" likewise
    s = re.sub(r"ər(?=[" + VOWELS + "])", "ɚɹ", s)
    s = re.sub(r"ər", "ɚ", s)
    s = re.sub(r"ɜːr(?![" + VOWELS + "])", "ɜː", s)
    s = s.replace("r", "ɹ")
    # stress marks go right before the vowel they stress (espeak: nˈɛfɹɑːn, not ˈnɛfrɑn)
    out, i = [], 0
    marks = []
    for ch in s:
        if ch in "ˈˌ":
            marks.append(ch)
            continue
        if marks and ch in VOWELS:
            out.append("ˈ" if "ˈ" in marks else "ˌ")
            marks = []
        out.append(ch)
    s = "".join(out)
    # a one-syllable word with no mark gets its stress (espeak marks every stressed word: plˈæk)
    if "ˈ" not in s and "ˌ" not in s:
        nuclei = re.findall("[" + VOWELS + "]+", s)
        if len(nuclei) == 1:
            m = re.search("[" + VOWELS + "]", s)
            s = s[:m.start()] + "ˈ" + s[m.start():]
    # one primary stress per word: later ones become secondary
    def one_primary(w):
        first = w.find("ˈ")
        return w if first < 0 else w[:first + 1] + w[first + 1:].replace("ˈ", "ˌ")
    s = " ".join(one_primary(w) for w in s.split(" "))
    # stressed i / u are long in espeak (ˈiː, ˈuː)
    s = re.sub(r"([ˈˌ])([iu])(?!ː)", r"\1\2ː", s)
    return s


def skeleton(ipa):
    """A comparison key: segments and the primary stress, ignoring the small differences espeak makes on its own
    (flaps, length, secondary stress, which reduced vowel an unstressed syllable gets)."""
    s = unicodedata.normalize("NFC", ipa)
    for a, b in (("ˌ", ""), ("ː", ""), ("ʲ", ""), ("ɾ", "t"), ("ɚ", "əɹ"), ("ɹɹ", "ɹ"), ("ɜɹ", "ɜ"), (" ", ""), ("-", "")):
        s = s.replace(a, b)
    # unstressed reduced vowels are all one for this purpose
    s = re.sub(r"(?<!ˈ)[ɪʊəɐᵻ]", "ə", s)
    return s.replace("əɹɹ", "əɹ")


def letters_skeleton(ipa):
    return skeleton(ipa).replace("ˈ", "")


# ── espeak-ng answers (cached) ─────────────────────────────────────────────────────────────────────────────────────
_ph = None


def espeak_live():
    global _ph
    if _ph is None:
        try:
            from piper_tts.phonemize_espeak import EspeakPhonemizer   # pip install piper-tts
            p = EspeakPhonemizer()
            _ph = lambda t: " ".join("".join(x) for x in p.phonemize("en-us", t)).strip()
        except Exception:
            _ph = False
    return _ph


def espeak(text, cache):
    if text in cache:
        return cache[text]
    live = espeak_live()
    if not live:
        return None
    cache[text] = live(text)
    return cache[text]


# ── site vocabulary (which Telnyx words the site actually uses) ───────────────────────────────────────────────────
def site_words():
    lower, cased = set(), set()
    drop = re.compile(r"<(script|style|template)\b.*?</\1>", re.S | re.I)
    for d in SCAN_DIRS:
        for f in (ROOT / d).glob("*.html"):
            t = drop.sub(" ", f.read_text(encoding="utf-8", errors="ignore"))
            t = html.unescape(re.sub(r"<[^>]+>", " ", t))
            for w in re.findall(r"[A-Za-z][A-Za-z0-9]*", t):
                cased.add(w)
                lower.add(w.lower())
    return lower, cased


def entry_out(term, cat, source, case=False, plural=True, device=None, piper_ipa=None, piper_text=None, note=None):
    e = {"term": term, "cat": cat, "source": source}
    if case: e["case"] = True
    if not plural: e["plural"] = False
    if device: e["device"] = device
    if piper_ipa: e["piper_ipa"] = piper_ipa
    if piper_text: e["piper_text"] = piper_text
    if note: e["note"] = note
    return e


def resolve(h, cache, report):
    """House entry -> output entry (or None when neither engine needs it)."""
    term, ipa, say = h["term"], h.get("ipa") or "", h.get("say") or ""
    device = h.get("device", say or None)
    if device is False: device = None
    piper_ipa = piper_text = None
    if isinstance(h.get("piper"), str):
        piper_text = h["piper"]
    elif h.get("piper") is not False:
        es = espeak(term, cache)
        if ipa:
            ipa = to_espeak(ipa)
            if es is None or skeleton(es) != skeleton(ipa) or h.get("force_piper"):
                piper_ipa = ipa
        elif say:
            es_say = espeak(say, cache)
            if es is None or es_say is None or letters_skeleton(es) != letters_skeleton(es_say):
                piper_text = say
        report.append((term, "house", es, piper_ipa or piper_text or "(espeak already right)", device or ""))
    if not (device or piper_ipa or piper_text):
        return None
    return entry_out(term, h.get("cat", ""), "house", h.get("case", False), h.get("plural", True), device, piper_ipa,
                     piper_text, h.get("note"))


def build(report=None):
    report = [] if report is None else report
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    house = json.loads(HOUSE.read_text(encoding="utf-8"))
    langs = {}
    for lang, rows in house.get("langs", {}).items():
        out, seen = [], set()
        for h in rows:
            e = resolve(h, cache, report)
            seen.add(h["term"] if h.get("case") else h["term"].lower())
            if e: out.append(e)
        if lang == "en":
            lower, cased = site_words()
            n_tel = 0
            with TELNYX.open(encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    t, cat, verdict = r["text"].strip(), r["category"], r["telnyx_naturalhd_verdict"]
                    if cat == "acronym" or t.lower() in seen or t.lower() in TELNYX_SKIP or t.lower() not in lower:
                        continue
                    seen.add(t.lower())
                    device = r["alias"].strip().lower() if verdict == "HELPS" else None
                    ipa = to_espeak(r["ipa"]) if r["ipa"].strip() else None
                    es = espeak(t, cache)
                    piper_ipa = ipa if ipa and (es is None or skeleton(es) != skeleton(ipa)) else None
                    report.append((t, "telnyx " + verdict, es, piper_ipa or "(espeak already right)", device or ""))
                    if device or piper_ipa:
                        out.append(entry_out(t, cat, "telnyx", device=device, piper_ipa=piper_ipa))
                        n_tel += 1
        out.sort(key=lambda e: e["term"].lower())
        langs[lang] = out
    CACHE.write_text(json.dumps(dict(sorted(cache.items())), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    counts = {l: {"house": sum(e["source"] == "house" for e in v), "telnyx": sum(e["source"] == "telnyx" for e in v)}
              for l, v in langs.items()}
    return {
        "_about": "Listen pronunciation dictionary. GENERATED by tools/tts/build_lexicon.py from data/pronunciation-house.json "
                  "and the Telnyx medical pronunciation dictionary; never hand-edit. Bundled into the Listen player by "
                  "tools/tts/lexicon.py.",
        "attribution": "Includes data from the Telnyx Medical Pronunciation Dictionary (https://github.com/team-telnyx/"
                       "medical-pronunciation-dictionary), (c) 2026 Telnyx, Inc., CC BY 4.0 "
                       "(https://creativecommons.org/licenses/by/4.0/). Changes: filtered to words used on "
                       "renalcarematters.com, IPA converted to espeak-ng conventions, respellings lowercased.",
        "version": 1,
        "counts": counts,
        "langs": langs,
    }


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def main():
    rep = []
    data = build(rep)
    text = dump(data)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("pronunciation lexicon is stale: run python3 tools/tts/build_lexicon.py")
            sys.exit(1)
        print("pronunciation lexicon is current")
        return
    if "--report" in sys.argv:
        for t, src, es, piper, dev in rep:
            print(f"{t}\t{src}\tespeak={es}\tpiper={piper}\tdevice={dev}")
        print("Telnyx entries left out for review:", ", ".join(sorted(TELNYX_SKIP)))
    OUT.write_text(text, encoding="utf-8")
    print(f"pronunciation lexicon: {data['counts']} -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
