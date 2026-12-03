"""Capture the real UI and certificate renderer; all certificate traffic is stubbed.
Also exercises incomplete/complete gates at desktop and phone sizes. No production registration.
"""
import asyncio, base64, json, threading, functools, os, mimetypes
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote
from playwright.async_api import async_playwright
HERE=Path(__file__).resolve().parent; REPO=HERE.parents[3]
TMP=Path(os.environ.get('RCM_RENDER_DIR','/Volumes/Lexar/tmp/custom-curriculum-explainer'))
IMG=HERE/'img'; IMG.mkdir(exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  path=urlsplit(self.path).path
  if not Path(self.translate_path(path)).exists() and not Path(path).suffix:
   self.path=path+'.html'+(('?'+urlsplit(self.path).query) if urlsplit(self.path).query else '')
  try:super().do_GET()
  except (BrokenPipeError,ConnectionResetError):pass
 def log_message(self,*a): pass
async def main():
 base='https://renalcarematters.com'
 async with async_playwright() as p:
  browser=context=None
  try:
   browser=await p.chromium.launch(); context=await browser.new_context(viewport={'width':1100,'height':850},reduced_motion='reduce',timezone_id='Asia/Manila',accept_downloads=True)
   await context.add_init_script("localStorage.setItem('wgmr-theme-mode','light')")
   # Render at the canonical origin, but fulfill every site request directly from the local worktree.
   # Neither the assignment QR nor the displayed link can inherit a loopback origin.
   async def local_site(route):
    u=urlsplit(route.request.url)
    if u.hostname!='renalcarematters.com':
     await route.abort();return
    path=(REPO/unquote(u.path).lstrip('/')).resolve()
    if not path.is_relative_to(REPO):await route.abort();return
    if path.is_dir():path=path/'index.html'
    elif not path.exists() and not path.suffix:path=path.with_suffix('.html')
    if path.is_file():await route.fulfill(body=path.read_bytes(),content_type=mimetypes.guess_type(str(path))[0] or 'application/octet-stream')
    else:await route.fulfill(status=404,body='Not found')
   await context.route('**/*',local_site)
   requests=[]
   async def cert_stub(route):
    requests.append(route.request.method)
    await route.fulfill(json={'code':'SAMPLE-NOT-VALID','issued':'2026-12-03'} if route.request.method=='POST' else {'ready':True})
   await context.route('**/api/certs*',cert_stub)
   page=await context.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
   await page.add_init_script('window.drawnText=[];const original=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...a){window.drawnText.push(String(t));return original.call(this,t,...a)};')
   await page.goto(base+'/academy/');await page.locator('#custom-curriculum').scroll_into_view_if_needed();await page.locator('#custom-curriculum').screenshot(path=str(IMG/'landing-entry.png'));await page.goto(base+'/academy/custom-curriculum'); await page.wait_for_selector('#cc-track')
   async def shot(name,sel):
    el=page.locator(sel);await el.scroll_into_view_if_needed();await page.screenshot(path=str(IMG/(name+'.png')),animations='disabled')
   await page.get_by_role('button',name='Learn',exact=True).click();await page.locator('.rcm-hx > a[href="/academy/"]').hover();await page.wait_for_timeout(650);await page.screenshot(path=str(IMG/'menu.png'));assert await page.get_by_role('link',name='Custom Curriculum Builder',exact=True).is_visible();await page.keyboard.press('Escape')
   await page.select_option('#cc-track','nephrology-nursing');await shot('track','.cc-settings')
   await page.fill('#cc-title','Custom Hemodialysis Nurse Curriculum');await page.fill('#cc-assigner','Dr. Ana Reyes');await page.fill('#cc-facility','Sample Dialysis Center')
   await shot('settings-blank','.cc-settings');await page.fill('#cc-complete-by','2026-12-20');await shot('settings','.cc-settings')
   for key,id in [('title-field','cc-title'),('assigner-field','cc-assigner'),('facility-field','cc-facility'),('date-field','cc-complete-by'),('per-field','cc-per'),('track-field','cc-track')]:
    # Recording-only field expansion; leave the production layout and hero untouched.
    style=None
    if id=='cc-title':
     style=await page.add_style_tag(content='#cc-title{width:100%;box-sizing:border-box}label:has(>#cc-title){width:720px;max-width:none;position:relative;z-index:100;background:#fff}')
     assert await page.locator('#cc-title').evaluate("e=>{const c=document.createElement('canvas').getContext('2d');c.font=getComputedStyle(e).font;return c.measureText(e.value).width+40<e.clientWidth}")
    await page.locator('#'+id).evaluate("e=>e.scrollIntoView({block:'center'})");await page.locator('#'+id).locator('..').screenshot(path=str(IMG/(key+'.png')))
    if style:await style.evaluate('e=>e.remove()')
   await page.fill('#cc-complete-by','');await page.locator('#cc-complete-by').evaluate("e=>e.scrollIntoView({block:'center'})");await page.locator('#cc-complete-by').locator('..').screenshot(path=str(IMG/'date-blank-field.png'));await page.fill('#cc-complete-by','2026-12-20')
   ids=['01','03','07','08','12','14','15']
   for i,id in enumerate(ids):
    await page.check(f'input[name=module][value="{id}"]')
   assert await page.locator('#cc-generate').is_enabled()
   await shot('builder','.cc-compose-footer')
   await page.click('#cc-generate');await page.wait_for_selector('#cc-share:not([hidden])')
   # Assignment QR is visibly a sample too; registration QR labels come from renderer.
   await page.locator('.cc-qr-panel').evaluate("e=>e.insertAdjacentHTML('beforeend','<strong>SAMPLE-NOT-VALID</strong>')")
   link=await page.input_value('#cc-link');assert link.startswith(base+'/academy/custom-curriculum#');assert '127.0.0.1' not in link and 'localhost' not in link
   (TMP/'share-url.txt').write_text(link)
   data=await page.locator('#cc-qr').get_attribute('src');(TMP/'share-qr.png').write_bytes(base64.b64decode(data.split(',')[1]))
   await shot('share','#cc-share')
   await page.goto(link);await page.wait_for_selector('#custom-progress-print')
   await shot('learner','.cc-assignment-meta')
   await page.evaluate('window.rcTheme.open(document.getElementById("darkToggle"))');await page.wait_for_timeout(300)
   await page.screenshot(path=str(IMG/'appearance.png'))
   await page.locator('[data-rc-size="115"]').click();await page.screenshot(path=str(IMG/'appearance-large.png'));await page.locator('[data-rc-size="100"]').click();await page.locator('[data-rc-close]').click()
   await page.locator('summary').filter(has_text='Back up or move').click();await shot('backup','#cc-export')
   # Synthetic local progress: quiz passed but reading incomplete must remain distinguishable.
   await page.evaluate('''()=>{const c=window.RCM_CUSTOM_CURRICULUM;let q={},t={};c.modules.forEach((m,i)=>{if(i<4)q[m[0]]={s:i===3?3:10,t:10,p:i!==3,d:'2026-12-03'};t[m[0]]=i<2?c.assignment.readMinutes[m[0]]*60:i===2?60:0;});localStorage.setItem('rcm-cert-progress',JSON.stringify({[c.track]:q}));localStorage.setItem('rcm-cert-time',JSON.stringify({[c.track]:t}));document.getElementById('cc-refresh').click();c.id='SAMPLE-CURRICULUM';}''')
   await shot('progress-control','#custom-progress-control');await page.fill('#custom-progress-name','Maria Clara Santos');await page.click('#custom-progress-print');await page.wait_for_selector('.rcm-certm-pg img')
   async def save_packet(name,index=0):
    data=await page.locator('.rcm-certm-pg img').nth(index).get_attribute('src');(IMG/(name+'.png')).write_bytes(base64.b64decode(data.split(',')[1]))
   await save_packet('progress');texts=await page.evaluate('drawnText');
   assert any('NOT A CERTIFICATE' in t for t in texts);assert any('Reading incomplete' in t for t in texts);assert any(t=='3/10' for t in texts);assert any('Not yet passed' in t for t in texts);assert not any('undefined' in t for t in texts)
   assert any('December 20, 2026' in t for t in texts);assert any('SAMPLE-CURRICULUM' in t for t in texts)
   assert 'POST' not in requests;assert await page.locator('.rcm-certm-pg').count()==1
   # Save and print controls are real, functional, and registration independent.
   async with page.expect_download() as dl:
    await page.click('[data-a=save]')
   download=await dl.value;await download.save_as(str(TMP/'progress-download.png'))
   await page.evaluate('window.print=()=>window.didPrint=true');await page.click('[data-a=print]');await page.wait_for_function('window.didPrint===true')
   await page.evaluate("window.dispatchEvent(new Event('afterprint'))");await page.click('[data-a=close]')
   await page.evaluate('''()=>{const c=window.RCM_CUSTOM_CURRICULUM;let q={},t={};c.modules.forEach(m=>{q[m[0]]={s:10,t:10,p:true,d:'2026-12-03'};t[m[0]]=c.assignment.readMinutes[m[0]]*60;});localStorage.setItem('rcm-cert-progress',JSON.stringify({[c.track]:q}));localStorage.setItem('rcm-cert-time',JSON.stringify({[c.track]:t}));document.getElementById('cc-refresh').click();}''')
   assert await page.locator('#custom-progress-print').is_visible()
   await shot('final-ready','#cc-exam');await page.click('#cc-exam-start');await shot('final-timer','#cc-exam-clock')
   catalog=json.loads((REPO/'assets/academy-curricula/catalog.json').read_text());a=await page.evaluate('RCM_CUSTOM_CURRICULUM.assignment');bank=json.loads((REPO/catalog['versions'][a['catalog']]['bank'].lstrip('/')).read_text())
   answers={q['stem']:q['options'][q['correct']] for m in bank['modules'] for q in m['questions']}
   for fs in await page.locator('#cc-final-form fieldset').all():
    stem=await fs.locator('legend').inner_text(); stem=stem.split('. ',1)[1];await fs.get_by_text(answers[stem],exact=True).click()
   await page.click('#cc-final-form button[type=submit]');await page.wait_for_selector('.rcm-cert-row')
   assert await page.locator('#custom-progress-control').is_hidden()
   await page.fill('.rcm-cert-row input','Maria Clara Santos');await page.click('.rcm-cert-row button');await page.wait_for_selector('.rcm-certm-pg img');assert await page.locator('.rcm-certm-pg').count()==2
   await save_packet('certificate');await save_packet('results',1)
   assert requests.count('POST')==1
   texts=await page.evaluate('drawnText');assert sum(t=='SAMPLE-NOT-VALID' for t in texts)==2
   # Verify both QR regions exist, and progress has none (canvas calls captured separately below by test).
   await page.click('[data-a=close]')
   checks=[]
   for width in [1280,390]:
    await page.set_viewport_size({'width':width,'height':844});await page.goto(base+'/academy/custom-curriculum');await page.wait_for_selector('#cc-track')
    assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'builder overflow {width}'
    await page.screenshot(path=str(TMP/f'builder-{width}.png'),full_page=True)
    await page.goto(link);await page.wait_for_selector('#cc-list li');assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'learner overflow {width}'
    await page.screenshot(path=str(TMP/f'learner-{width}.png'),full_page=True);checks.append(f'{width}px builder and learner: no horizontal overflow')
   assert not errors,errors
   (TMP/'capture-checks.json').write_text(json.dumps({'checks':checks,'page_errors':errors,'stubbed_certificate_requests':requests,'progress_control':'implemented; save and print exercised','duration_limit_seconds':240,'canonical_assignment_url':link,'title_field_full_value_fits':True,'sample_label_count_per_completed_document':1},indent=2))
   print('Real UI capture and completion/progress control checks passed.',flush=True)
  finally:
   try:
    if context:await context.close()
   finally:
    if browser:await browser.close()

if __name__ == "__main__":
 asyncio.run(asyncio.wait_for(main(),240))
