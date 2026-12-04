"""Listen + pronunciation dictionary, end to end in Chromium (Dec 4 2026).

    python3 tests/tts_listen_playwright.py

Opens real pages (an Academy module and a Journal Club appraisal) from a local static server, replaces the device voice
with a recorder (headless browsers have no voices, and the voices cannot be heard here), presses Listen, and checks for
every sentence that mentions "syncope":
  - the voice was given the respelling ("sing-kuh-pee"), never the page text;
  - the sentence highlight (CSS Custom Highlight "rcm-tts-sent") covers the ORIGINAL sentence on the page;
  - the page text is unchanged after reading.
Chromium only; browser, context and page are closed in a finally block; the run stops itself after 150 s.
"""
import functools, http.server, json, sys, threading, time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "/academy/nephrology-trainee-12-blood-pressure-cardiovascular.html",
    "/journal-club/bproad-esprit-intensive-blood-pressure.html",
]
LIMIT = 150

STUB = """
(() => {
  window.__spoken = [];
  const realNow = Date.now.bind(Date); let skew = 0;
  Date.now = () => realNow() + skew;            // each fake sentence "takes" 200 ms, so the player sees speech
  let es;
  Object.defineProperty(window, 'EasySpeech', { configurable: true, get() { return es; }, set(v) {
    es = v;
    const voice = { name: 'Test', voiceURI: 'test', lang: 'en-US', localService: true };
    v.init = () => Promise.resolve(true);
    v.voices = () => [voice];
    v.cancel = () => {};
    v.speak = (o) => {
      let hl = null;
      const h = window.CSS && CSS.highlights && CSS.highlights.get('rcm-tts-sent');
      if (h) for (const r of h) hl = r.toString();
      const cur = document.querySelector('.rcm-tts-cur');
      window.__spoken.push({ text: o.text, hl, cur: cur ? cur.textContent.replace(/\\s+/g, ' ').trim() : null });
      skew += 200;
      setTimeout(() => o.end && o.end(), 1);
      return Promise.resolve();
    };
  }});
  try { localStorage.setItem('rcm-tts-no-download', '1'); localStorage.setItem('rcm-tts-figs', '0'); } catch (e) {}
})();
"""


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    t_end = time.time() + LIMIT
    srv = serve()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    failures, checked = [], 0
    pw = browser = context = page = None
    try:
        pw = sync_playwright().start()
        browser = pw.chromium.launch()
        context = browser.new_context(service_workers="block")
        context.route("**/*", lambda route: route.abort() if not route.request.url.startswith(base) else route.continue_())
        context.add_init_script(STUB)
        for path in PAGES:
            page = context.new_page()
            page.on("dialog", lambda d: d.dismiss())
            page.goto(base + path, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_selector(".rcm-tts-launch", timeout=15000)
            before = page.evaluate("document.querySelector('main').textContent")
            page.click(".rcm-tts-launch")
            # read until the player finishes (or the time limit)
            while time.time() < t_end:
                done = page.evaluate("(document.querySelector('.rcm-tts-status')||{}).textContent || ''")
                if done.startswith("Finished"):
                    break
                page.wait_for_timeout(250)
            spoken = page.evaluate("window.__spoken")
            after = page.evaluate("document.querySelector('main').textContent")
            hits = [s for s in spoken if "sing-kuh-pee" in s["text"].lower()]
            if not hits:
                failures.append(f"{path}: no sentence with the respelling was spoken ({len(spoken)} sentences)")
            for s in hits:
                checked += 1
                if "syncope" in s["text"].lower():
                    failures.append(f"{path}: page word reached the voice: {s['text'][:120]}")
                if s["hl"] is not None and ("syncope" not in s["hl"].lower() or "sing-kuh" in s["hl"]):
                    failures.append(f"{path}: highlight does not cover the page sentence: {s['hl'][:120]}")
                if s["cur"] and "sing-kuh" in s["cur"]:
                    failures.append(f"{path}: the paragraph on screen was changed")
            with_hl = sum(1 for s in hits if s["hl"])
            if before != after:
                failures.append(f"{path}: page text changed while reading")
            print(f"{path}: {len(spoken)} sentences spoken, {len(hits)} with syncope respelled ({with_hl} with a sentence highlight)")
            for s in hits[:2]:
                print("   voice:", s["text"][:110])
                print("   shown:", (s["hl"] or s["cur"] or "")[:110])
            page.close(); page = None
    finally:
        for thing in (page, context, browser):
            try:
                if thing: thing.close()
            except Exception:
                pass
        try:
            if pw: pw.stop()
        except Exception:
            pass
        srv.shutdown()
    if failures:
        print("FAILED:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print(f"ok: {checked} syncope sentences checked")


if __name__ == "__main__":
    main()
