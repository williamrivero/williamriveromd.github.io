"""Run with python3 tools/kitchen/test_my_kidney_fit.py. Uses Playwright without network access."""
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = 'https://kitchen.test/kidney-kitchen/'


def local(route):
    path = (ROOT / urlparse(route.request.url).path.lstrip('/')).resolve()
    if path.is_dir():
        path /= 'index.html'
    if ROOT not in path.parents or path.suffix not in ('.js', '.html', '.css') or not path.is_file():
        route.fulfill(status=204)
    elif path.name == 'kidney-kitchen.js':
        # Expose internal functions only in the isolated test browser.
        body = path.read_text().replace('  function gradePlate(', '''
        window.testFit = {gradePlate, compute, fitPlan, fitView};
        function gradePlate(''')
        route.fulfill(body=body, content_type='application/javascript')
    else:
        route.fulfill(path=path)


def test_kitchen():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            context = browser.new_context(viewport={'width': 390, 'height': 844})
            context.route('**/*', local)
            errors = []
            context.on('page', lambda page: page.on('pageerror', lambda e: errors.append(str(e))))
            page = context.new_page()
            page.goto(URL)
            count = page.locator('[data-kk-card]').count()
            message = 'Based on a sample profile. Complete your kidney profile to personalize your score.'
            assert count > 0 and page.locator('.mkf + .mkf-sample').all_text_contents() == [message] * count
            assert not page.locator('.mkf-title', has_text='example').count()
            sample = context.new_page()
            sample.goto(URL+'tinolang-manok-sayote.html')
            assert sample.inner_text('.kk-kid .mkf + .mkf-sample') == message
            save = """(el, stage) => {
              el.value=stage;
              document.querySelector('#p-wt').value=60;
              el.form.requestSubmit();
            }"""
            page.eval_on_selector('#p-stage', save, '4')
            assert page.locator('.mkf[aria-label^="My Kidney-fit Score"]:not([aria-label*="example"])').count() == count
            assert page.locator('.mkf-sample').count() == 0
            sample.locator('.mkf-sample').wait_for(state='detached')
            sample.close()
            page.evaluate("""() => {
              const {gradePlate,compute,fitPlan,fitView} = testFit;
              const r = RCMKitchenData.recipes['tinolang-manok-sayote'];
              const p = {stage:'g4', weight:60};
              const plan = fitPlan(r,p,'nd',true), c = compute(r,'nd',true);
              const b = plan.b;
              c.t.kcal = b.energyLo;
              c.t.protein = b.proteinHi;
              c.t.phosphorus = 0;
              for (const [ratio,band] of [[1,0],[1.01,1],[1.25,1],[1.26,2],[1.5,2],[1.51,3],[2,3],[2.01,4]]) {
                c.t.sodium = ratio*b.sodium;
                const g = gradePlate(r,c,plan,{});
                if (g.band!==band || g.cap!==band) throw Error('Bad boundary '+ratio);
                const box = document.createElement('div');
                box.innerHTML = fitView(r,c,plan,p,false);
                if (box.querySelector('.is-grade').textContent!=='ABCDE'[band]) throw Error('Bad label');
              }
              c.unk.sodium.push('unknown');
              if (!gradePlate(r,c,plan,{}).error) throw Error('Missing sodium');
              for (const stage of ['g4','hd','pd']) {
                for (const recipe of Object.values(RCMKitchenData.recipes)) {
                  const plate = stage==='g4'?'nd':'hd';
                  const g=gradePlate(recipe,compute(recipe,plate,true),fitPlan(recipe,{stage,weight:60},plate,true),{});
                  if (!Number.isFinite(g.raw) || g.raw<0 || g.raw>100) throw Error(recipe.slug);
                }
              }
            }""")
            recipe = context.new_page()
            recipe.goto(URL+'tinolang-manok-sayote.html')
            recipe.click('[data-fit-math] summary')
            before = recipe.inner_text('[data-fit-math]')
            recipe.click('[data-rice="0"]')
            assert before != recipe.inner_text('[data-fit-math][open]')
            page.eval_on_selector('#p-stage', save, 'HD')
            recipe.locator('.kk-kid .who', has_text='Hemodialysis').wait_for()
            recipe.click('[data-plate=mine]')
            recipe.goto(URL)
            card = recipe.locator('[data-kk-card=tinolang-manok-sayote]')
            assert 'Personalized plate without rice' in card.text_content()
            page.eval_on_selector('input[name=allergy][value=fish]', 'el=>el.click()')
            assert page.locator('.kk-fitbox .unknown', has_text='Allergy conflict').count() > 0
            assert not errors, errors
            print(f'Passed {count} cards, three profiles, grade boundaries, portions and allergy checks')
        finally:
            browser.close()


if __name__ == '__main__':
    test_kitchen()
