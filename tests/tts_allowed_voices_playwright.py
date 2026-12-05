"""Regression: only Lessac/Ryan; cancel, legacy preferences and failures never invoke device speech."""
import functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
STUB = r"""
window.__device = 0; window.__models = []; window.__synth = 0;
speechSynthesis.speak = () => { window.__device++; };
localStorage.setItem('rcm-tts-voice', 'old-device-voice');
localStorage.setItem('rcm-tts-no-download', '1');
HTMLMediaElement.prototype.play = function () { return Promise.resolve(); };
window.Worker = class {
  terminate() {}
  postMessage(m) {
    if (m.type === 'init') {
      __models.push(m.cfg.model);
      setTimeout(() => this.onmessage({data: window.__mode === 'init-fail' ? {type:'error',stage:'init',message:'offline'} : {type:'ready'}}), 0);
    } else {
      __synth++;
      setTimeout(() => this.onmessage({data:(window.__mode === 'success' ? {type:'audio',id:m.id,pcm:new Float32Array(100),rate:22050} : {type:'error',id:m.id,message:'synthesis failed'})}), 0);
    }
  }
};
"""
try:
  with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for path in ['/journal-club/flow-semaglutide-kidney-incretins.html', '/academy/nephrology-trainee-12-blood-pressure-cardiovascular.html', '/guides/lupus-nephritis.html']:
      for mode in ['cancel', 'init-fail', 'synth-fail', 'unsupported', 'success']:
        page = browser.new_page()
        errors=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script(STUB + f"\nwindow.__mode = '{mode}';" + ('window.Worker = undefined;' if mode == 'unsupported' else ''))
        page.route('**/*', lambda route: route.continue_() if route.request.url.startswith('http://127.0.0.1:') else route.abort())
        page.on('dialog', lambda d: d.dismiss() if mode == 'cancel' else d.accept())
        page.goto(f'http://127.0.0.1:{server.server_port}{path}')
        page.locator('.rcm-tts-launch').click()
        page.wait_for_timeout(700)
        values = page.locator('.rcm-tts-voice option').evaluate_all('(xs) => xs.map(x => x.value)')
        assert values == ['piper:lessac','piper:ryan'], (path,mode,values)
        assert page.evaluate('localStorage.getItem("rcm-tts-voice")') == 'piper:lessac'
        assert page.evaluate('__device') == 0
        assert page.locator('body').evaluate('(el) => el.classList.contains("rcm-tts-playing")') == (mode == 'success'), (path,mode)
        status = page.locator('.rcm-tts-status').inner_text()
        if mode == 'success':
          assert page.evaluate('__synth') > 0
          assert all('lessac' in m for m in page.evaluate('__models'))
        if mode == 'cancel': assert page.evaluate('__models.length') == 0
        if mode == 'synth-fail':
          assert page.evaluate('__models.length') == 2, (mode,status)
          assert 'retry' in status.lower(), status
        if mode == 'init-fail': assert 'could not load' in status.lower(),status
        if mode == 'unsupported': assert 'unavailable' in status.lower(),status
        if mode == 'init-fail':
          page.select_option('.rcm-tts-voice','piper:ryan')
          page.wait_for_timeout(150)
          assert page.evaluate('__models.at(-1).includes("ryan")')
          assert page.evaluate('localStorage.getItem("rcm-tts-voice")') == 'piper:ryan'
        assert not errors, errors
        print('PASS',path,mode)
        page.close()
    browser.close()
finally:
  server.shutdown()
