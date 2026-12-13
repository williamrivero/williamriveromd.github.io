"""Tagalog narration for the Listen player (Dec 12 2026, Dr. Rivero).

Guides with a Tagalog translation can be read aloud in Tagalog with two Microsoft neural voices, fil-PH Blessica
(female) and fil-PH Angelo (male), shown in the player as "Tag · Blessica" / "Tag · Angelo" beside "Eng · Lessac" /
"Eng · Ryan". The audio is made once, here, and served as static files: one MP3 per spoken sentence at
audio/tl/<voice>/<key>.mp3, where key = cyrb53 of the sentence exactly as the player speaks it (sentKey() in
assets/academy-listen.js). Identical sentences across guides share a file, and an edited sentence simply gets a new
file, so re-running only synthesizes what changed.

How the sentences are found: the page is opened in headless Chrome, switched to Tagalog in the Patients & Families
view, and the player's own window.rcmListenSentences() lists what it would speak, so the build and the player can
never disagree about sentence splitting or text clean-up.

Engines:
  azure  (default, the production source Dr. Rivero chose): Azure AI Speech REST API. Needs the environment variables
         AZURE_SPEECH_KEY and AZURE_SPEECH_REGION (e.g. southeastasia). Run it on the Mac, where the key lives; never
         commit the key. The free F0 tier covers 0.5 million characters a month.
  edge   free Edge read-aloud endpoint (edge-tts package), same voices; for local previews only, not for the live site.

When every sentence of a page has audio for its voice(s) (TRACK_VOICE), the page gets
<meta name="rcm-listen-tl" content="/audio/tl/" data-voice="angelo"> in its head, which is what makes the player offer the Tag voices on that page.

    python3 tools/tts/build_tl_audio.py guides/understanding-ckd.html            # Azure, both voices
    python3 tools/tts/build_tl_audio.py --engine edge guides/understanding-ckd.html
    python3 tools/tts/build_tl_audio.py --report guides/*.html                    # sentences / characters / missing, no synthesis
Needs: pip install playwright (uses /usr/bin/google-chrome or Playwright's Chrome channel); edge engine: pip install edge-tts.
After a first run on a page, bundle the player as usual (python3 tools/academy/apply_listen.py) if it changed.
"""
import argparse, asyncio, functools, html, http.server, json, os, sys, threading, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "audio" / "tl"
VOICES = {"blessica": "fil-PH-BlessicaNeural", "angelo": "fil-PH-AngeloNeural"}
META = '<meta name="rcm-listen-tl" content="/audio/tl/" data-voice="%s">'
# One Tag voice per track (Dr. Rivero, Dec 12 2026): Angelo for the technician tracks, Blessica for support staff and
# PhilHealth & HMO claims. Pages not listed here get both voices. Dec 13 2026 (William's decision card): the support staff
# and claims tracks offer BOTH (Blessica first, the default; Angelo second).
TRACK_VOICE = {
    "hemodialysis-technician": "angelo", "water-treatment-technician": "angelo",
    "dialysis-biomedical-technician": "angelo", "dialyzer-reprocessing-technician": "angelo",
    "dialysis-unit-support-staff": "blessica,angelo", "philhealth-claims": "blessica,angelo",
}


def voices_for(rel):
    import re as _re
    stem = Path(rel).stem
    m = _re.match(r"(.+?)-\d\d-", stem)
    v = TRACK_VOICE.get(m.group(1)) if m else None
    return v.split(",") if v else list(VOICES)
FORMAT = "audio-24khz-48kbitrate-mono-mp3"
SILENCE = Path(__file__).with_name("silence-300ms.mp3")


def _imul(a, b):
    return (a * b) & 0xFFFFFFFF


def sent_key(s):
    """cyrb53 over UTF-16 code units, identical to sentKey() in assets/academy-listen.js."""
    h1, h2 = 0xDEADBEEF, 0x41C6CE57
    b = s.encode("utf-16-le")
    for i in range(0, len(b), 2):
        ch = b[i] | (b[i + 1] << 8)
        h1 = _imul(h1 ^ ch, 2654435761)
        h2 = _imul(h2 ^ ch, 1597334677)
    h1 = _imul(h1 ^ (h1 >> 16), 2246822507) ^ _imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = _imul(h2 ^ (h2 >> 16), 2246822507) ^ _imul(h1 ^ (h1 >> 13), 3266489909)
    return format(4294967296 * (0x1FFFFF & h2) + h1, "x")


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def sentences(pages):
    from playwright.sync_api import sync_playwright
    srv = serve()
    port = srv.server_address[1]
    out = {}
    with sync_playwright() as p:
        exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch(channel="chrome")
        ctx = browser.new_context(service_workers="block")
        ctx.route("**/*", lambda r: r.abort() if not r.request.url.startswith(f"http://127.0.0.1:{port}") else r.continue_())
        for rel in pages:
            page = ctx.new_page()
            page.goto(f"http://127.0.0.1:{port}/{rel}", wait_until="domcontentloaded")
            page.wait_for_function("typeof window.rcmListenSentences === 'function'", timeout=20000)
            page.evaluate("""() => {
                if (/\\/guides\\//.test(location.pathname) && document.body.classList.contains('physician-mode')) {
                  const t = document.querySelector('#tab-pt, .audience-tabs [data-mode="patient"]'); if (t) t.click(); }
                const c = document.getElementById('glb-tl'); if (c) c.click(); }""")
            page.wait_for_timeout(300)
            ok = page.evaluate("() => { const c = document.getElementById('glb-tl'); return !!c && c.classList.contains('active') && !(/\\/guides\\//.test(location.pathname) && document.body.classList.contains('physician-mode')); }")
            out[rel] = page.evaluate("() => window.rcmListenSentences()") if ok else None
            page.close()
        browser.close()
    srv.shutdown()
    return out


def ssml(text, voice):
    return ('<speak version="1.0" xml:lang="fil-PH"><voice name="%s">%s</voice></speak>' % (voice, html.escape(text, quote=False)))


def synth_azure(text, voice, dest):
    key, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    if not key or not region:
        sys.exit("Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION (or use --engine edge for a local preview).")
    req = urllib.request.Request(
        f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml(text, voice).encode("utf-8"),
        headers={"Ocp-Apim-Subscription-Key": key, "Content-Type": "application/ssml+xml",
                 "X-Microsoft-OutputFormat": FORMAT, "User-Agent": "rcm-tl-audio"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                dest.write_bytes(r.read())
            return
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < 4:     # free tier: 20 requests a minute; back off and retry
                time.sleep(int(e.headers.get("Retry-After") or 0) or 4 * (attempt + 1))
                continue
            raise


def synth_edge(text, voice, dest):
    import edge_tts
    asyncio.run(edge_tts.Communicate(text, voice, proxy=os.environ.get("HTTPS_PROXY")).save(str(dest)))


def add_meta(rel, voices):
    path = ROOT / rel
    t = path.read_text(encoding="utf-8")
    tag = META % ",".join(voices)
    if tag in t:
        return False
    import re as _re
    t = _re.sub(r'<meta name="rcm-listen-tl"[^>]*>\n?', "", t)
    i = t.find("</head>")
    path.write_text(t[:i] + tag + "\n" + t[i:], encoding="utf-8")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pages", nargs="+", help="guide files, e.g. guides/understanding-ckd.html")
    ap.add_argument("--engine", choices=["azure", "edge"], default="azure")
    ap.add_argument("--voices", default="", help="override the per-track voice, e.g. blessica,angelo")
    ap.add_argument("--report", action="store_true", help="count only; synthesize nothing")
    a = ap.parse_args()
    pages = [str(Path(p).resolve().relative_to(ROOT)) for p in a.pages]
    only = [v.strip() for v in a.voices.split(",") if v.strip()] if a.voices else None
    synth = synth_azure if a.engine == "azure" else synth_edge
    found = sentences(pages)
    total_chars = 0
    for rel, sents in found.items():
        if not sents:
            print(f"{rel}: no Tagalog view, skipped")
            continue
        uniq = list(dict.fromkeys(sents))
        voices = only or voices_for(rel)
        chars = sum(len(s) for s in uniq)
        missing = {v: [s for s in uniq if not (OUT / v / f"{sent_key(s)}.mp3").exists()] for v in voices}
        print(f"{rel}: {len(uniq)} sentences, {chars:,} characters; missing " +
              ", ".join(f"{v} {len(m)}" for v, m in missing.items()))
        if a.report:
            total_chars += sum(len(s) for m in missing.values() for s in m)
            continue
        for v, todo in missing.items():
            (OUT / v).mkdir(parents=True, exist_ok=True)
            for n, s in enumerate(todo, 1):
                dest = OUT / v / f"{sent_key(s)}.mp3"
                if not any(ch.isalnum() for ch in s):         # nothing to say (a lone symbol): a short silence keeps the place
                    dest.write_bytes(SILENCE.read_bytes())
                    continue
                try:
                    synth(s, VOICES[v], dest)
                except Exception as e:                          # report the sentence, keep going; the page stays off until fixed
                    print(f"  {v}: FAILED {s[:80]!r}: {e.__class__.__name__}")
                if n % 25 == 0:
                    print(f"  {v}: {n}/{len(todo)}")
        complete = all((OUT / v / f"{sent_key(s)}.mp3").exists() for v in voices for s in uniq)
        if complete and add_meta(rel, voices):
            print(f"  {rel}: Tag voices turned on")
    if a.report:
        print(f"characters still to synthesize: {total_chars:,}")


if __name__ == "__main__":
    main()
