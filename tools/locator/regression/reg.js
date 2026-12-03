require('./guard.js');
// usage: node reg.js <url> <round> [prevRound]   WebKit, touch, iPad 1180x820 <-> 820x1180, Light+Dark, rotation cycle, panel open/closed.
const pw = require('playwright'), fs = require('fs'), path = require('path'), os = require('os');
const [base, round, prev] = process.argv.slice(2);
const root = process.env.KC_REGRESSION_OUT || path.join(os.homedir(), 'Downloads/Dialysis Locator/preview/regression'); const out = path.join(root, round); fs.mkdirSync(out, { recursive: true });
const R = { round, url: base, checks: [], shots: [] }; const fail = (name, ok, detail) => { R.checks.push({ name, ok: !!ok, detail }); };
const T = (n, ms = 40000) => Promise.race([n, new Promise((_, rj) => setTimeout(() => rj(new Error('step timeout')), ms))]);
const sel = (testid, id) => `[data-testid="${testid}"], ${id}`;
async function metrics(p, tag) {
  return p.evaluate(() => {
    const q = s => document.querySelector(s); const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height), vis: !!e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden' }; };
    const vw = innerWidth, vh = innerHeight;
    const search = q('[data-testid="locator-search-row"] #lc-q, #lc-q') || q('#lc-q');
    const col = search && (search.closest('#lc-centers, .lc-drawer, #lc-bar') || search.parentElement);
    const map = q('#lc-map'); const legend = q('[data-testid="locator-pop-legend"], #lc-pop-map-legend');
    const qs = q('#lc-quick-start'); const chips = qs ? [...qs.querySelectorAll('button,a')] : [];
    const trunc = []; const clipped = [];
    const row = qs ? qs.parentElement : null;
    const rowStyle = row ? getComputedStyle(row) : null;
    const scrolls = row && (['auto', 'scroll'].includes(rowStyle.overflowX) || (qs && ['auto', 'scroll'].includes(getComputedStyle(qs).overflowX)));
    for (const c of chips) { const b = c.getBoundingClientRect(); if (c.offsetParent === null) continue; if (c.scrollWidth > c.clientWidth + 1) trunc.push(c.textContent.trim().slice(0, 24)); if (!scrolls && (b.right > vw + 1 || b.left < -1)) clipped.push(c.textContent.trim().slice(0, 24)); }
    const count = q('#lc-count'); const countTrunc = count && count.offsetParent !== null && (count.scrollWidth > count.clientWidth + 1);
    const selects = [...document.querySelectorAll('#lc-more select, #lc-region, #lc-prov, #lc-sector')].filter(e => e.offsetParent !== null);
    const selTrunc = selects.filter(s => { const o = s.options[s.selectedIndex]; return o && o.text.length * 7.2 > s.clientWidth - 24; }).map(s => s.id + ':' + s.options[s.selectedIndex].text.slice(0, 30));
    const panel = q('#lc-panel, [data-testid="locator-details-panel"]'); const pr = panel && panel.getClientRects().length ? panel.getBoundingClientRect() : null; const cs = panel ? getComputedStyle(panel) : null; const onscreen = pr && pr.right > 0 && pr.left < vw && pr.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && !panel.closest('[inert],[hidden],[aria-hidden="true"]') && (() => { const h = document.elementFromPoint(Math.min(vw - 1, Math.max(0, pr.left + pr.width / 2)), Math.min(vh - 1, Math.max(0, pr.top + pr.height / 2))); return !!h && panel.contains(h); })(); const closeBtn = document.querySelector('[data-testid="locator-details-close"]'); const detailsOpen = !!(closeBtn && closeBtn.getClientRects().length && getComputedStyle(closeBtn).visibility !== 'hidden' && !closeBtn.closest('[inert]')); const bar = onscreen && detailsOpen ? panel.querySelector('.lc-panel-actions') : null; /* r9: only the on-screen details panel; hidden tile/popover bars were false positives */ const acts = bar ? [...bar.children].filter(e => e.getClientRects().length) : []; const actBottom = acts.length ? Math.max(...acts.map(e => e.getBoundingClientRect().bottom)) : null; const actWrap = acts.filter(e => e.scrollWidth > e.clientWidth + 1 || e.getBoundingClientRect().height > 70).map(e => e.textContent.trim().slice(0, 16));
    return { actBottom, actWrap, vw, vh, search: r(search), col: r(col), map: r(map), legend: r(legend), count: r(count), countText: count ? count.innerText.slice(0, 80) : null, countTrunc: !!countTrunc, chipsTrunc: trunc, chipsClipped: clipped, rowScrolls: !!scrolls, selTrunc, panel: r(panel && panel.getClientRects().length ? panel : null), centersOpen: !!q('#lc-tab-l[aria-expanded="true"]'), filtersOpen: !!q('#lc-tab-r[aria-expanded="true"]'), tabs: [r(q('#lc-tab-l')), r(q('#lc-tab-r'))] };
  });
}
function assertM(tag, m, portrait) {
  if (m.search && m.col && m.centersOpen) fail(`${tag}: search width >= 80% of column`, m.search.w >= 0.8 * m.col.w, `${m.search.w} / ${m.col.w}`);
  fail(`${tag}: no chip cut off in title row`, m.chipsTrunc.length === 0 && m.chipsClipped.length === 0, JSON.stringify({ trunc: m.chipsTrunc, clipped: m.chipsClipped, scrolls: m.rowScrolls }));
  fail(`${tag}: count note not truncated`, !m.countTrunc, m.countText);
  fail(`${tag}: selects not truncated`, m.selTrunc.length === 0, JSON.stringify(m.selTrunc));
  if (m.legend && m.legend.vis && m.map) { const cx0 = m.map.x + m.map.w * 0.3, cx1 = m.map.x + m.map.w * 0.7, cy0 = m.map.y + m.map.h * 0.3, cy1 = m.map.y + m.map.h * 0.7; const ov = !(m.legend.x + m.legend.w < cx0 || m.legend.x > cx1 || m.legend.y + m.legend.h < cy0 || m.legend.y > cy1); fail(`${tag}: legend not over map center`, !ov, JSON.stringify(m.legend)); }
  if (portrait && m.map) fail(`${tag}: map width >= 50% of viewport (portrait)`, m.map.w >= 0.5 * m.vw, `${m.map.w} / ${m.vw}`);
  if (m.panel && m.actBottom != null) { fail(`${tag}: panel actions visible without scrolling`, m.actBottom <= m.vh, `${m.actBottom} / ${m.vh}`); fail(`${tag}: panel action labels not wrapped`, m.actWrap.length === 0, JSON.stringify(m.actWrap)); }
  if (portrait) fail(`${tag}: not both drawers open (portrait)`, !(m.centersOpen && m.filtersOpen), `centers ${m.centersOpen} filters ${m.filtersOpen}`);
}
(async () => {
  for (const [engine,theme] of [['webkit','dark'],['webkit','light'],['chromium','dark']]) {
    let b, ctx; const k = engine+'-'+theme;
    try {
      b = await pw[engine].launch(); ctx = await b.newContext({ viewport: { width: 1180, height: 820 }, hasTouch: true, deviceScaleFactor: 2, colorScheme: theme });
      const p = await ctx.newPage(); await p.addInitScript(t => { try { localStorage.setItem('wgmr-theme-mode', t); } catch (e) {} }, theme);
      const shot = async name => { const f = `${k}-${name}.png`; await p.screenshot({ path: path.join(out, f) }); R.shots.push(f); };
      const rotate = async (w, h) => { await p.setViewportSize({ width: w, height: h }); await p.evaluate(() => { window.dispatchEvent(new Event('orientationchange')); }); await p.waitForTimeout(1800); };
      const open = async id => { const t = p.locator(id); if ((await t.getAttribute('aria-expanded')) !== 'true') { await t.tap({ timeout: 5000 }).catch(() => {}); await p.waitForTimeout(900); } };
      await p.goto(base + '?show=hd,yakap', { waitUntil: 'load' }); await p.waitForTimeout(7000);
      const steps = [];
      // 1 landscape, closed panel: open both sides if the layout allows
      await open('#lc-tab-l'); await open('#lc-tab-r'); await shot('1-landscape-both'); steps.push(['1-landscape-both', await metrics(p), false]);
      // 2 rotate to portrait
      await rotate(820, 1180); await shot('2-portrait-after-rotation'); steps.push(['2-portrait-after-rotation', await metrics(p), true]);
      // 3 portrait with centers open, then open a panel
      await open('#lc-tab-l'); await shot('3-portrait-centers'); steps.push(['3-portrait-centers', await metrics(p), true]);
      await p.locator('#lc-list .lc-open').first().tap({ timeout: 6000 }).catch(() => {}); await p.waitForTimeout(2500); await shot('4-portrait-panel-open'); steps.push(['4-portrait-panel-open', await metrics(p), true]);
      // 4 rotate back with the panel open
      await rotate(1180, 820); await shot('5-landscape-panel-open-after-rotation'); steps.push(['5-landscape-panel-open-after-rotation', await metrics(p), false]);
      await p.keyboard.press('Escape'); await p.waitForTimeout(800); await shot('6-landscape-panel-closed'); steps.push(['6-landscape-panel-closed', await metrics(p), false]);
      // 5 portrait load fresh
      await p.goto(base + '?show=hd,yakap', { waitUntil: 'load' }); await rotate(820, 1180); await p.waitForTimeout(5000); await shot('7-portrait-fresh'); steps.push(['7-portrait-fresh', await metrics(p), true]);
      // R9 P0: emulated touch lifecycle, hit testing, drawer side and disclosure.
      for (const [width,height] of (engine==='chromium' ? [[390,844]] : [[1180,820],[820,1180]])) {
        await rotate(width,height);
        for (let cycle=0;cycle<5;cycle++) {
          for (const side of ['l','r']) {
            const tab=p.locator('#lc-tab-'+side);
            if (await tab.isVisible()) { await tab.tap(); await p.waitForTimeout(100); await p.evaluate(()=>window.dispatchEvent(new Event('lc:close-drawers'))); }
          }
          const tile=p.locator('#lc-list .lc-open').first();
          if (await tile.isVisible()) { await tile.tap(); await p.waitForTimeout(150); const x=p.locator('[data-testid="locator-details-close"]'); if(await x.isVisible()) await x.tap(); }
        }
        fail(`P0/${width}: no stale overlay or map inertness`, await p.evaluate(()=>!document.querySelector('.lc-mapwrap').inert && !document.querySelector('.atl-scrim.atl-open') && !document.documentElement.classList.contains('atl-lock')), 'five close cycles');
        await open('#lc-tab-r');
        if(width===820) fail('P0: Filters opens from right',await p.locator('#lc-details').evaluate(e=>e.getBoundingClientRect().right>innerWidth*.9),'portrait right edge');
        fail(`P0/${width}: uniform scoped counts`,await p.locator('#lc-show').evaluate(e=>!e.textContent.includes('source records')),'unloaded types explicitly request activation');
        fail(`P0/${width}: More services has no reserved row gap`,await p.locator('#lc-more-services').evaluate(e=>e.open || e.getBoundingClientRect().height<=e.querySelector('summary').getBoundingClientRect().height+2),'closed disclosure height');
        await shot(`p0-${width}-filters`);
        for(const selector of ['#lc-show .lc-chip','[data-testid="locator-details-call"]','[data-testid="locator-details-directions"]','.atl-x']) {
          const target=p.locator(selector).first();
          if(await target.isVisible()) {
            fail(`P0/${width}: manipulation ${selector}`,await target.evaluate(e=>getComputedStyle(e).touchAction==='manipulation'),'native double-tap suppression');
            // Prevent navigation while retaining real touch input and viewport behavior.
            await target.evaluate(e=>e.addEventListener('click',ev=>{ev.preventDefault();ev.stopImmediatePropagation();},{capture:true}));
            for(let tap=0;tap<4;tap++) await target.tap();
          }
        }
        fail(`P0/${width}: repeated taps keep scale 1`,await p.evaluate(()=>!visualViewport || visualViewport.scale===1),'touch emulation, not a physical device');
        await p.evaluate(()=>window.dispatchEvent(new Event('lc:close-drawers')));
        fail(`P0/${width}: uncovered map receives hits`,await p.locator('#lc-map').evaluate(e=>{const r=e.getBoundingClientRect(),hit=document.elementFromPoint(r.x+r.width*.65,r.y+r.height*.5);return !!hit && e.contains(hit);}), 'elementFromPoint');
      }
      const approx=await p.evaluate(()=>{const notes=[...document.querySelectorAll('.lc-prec')].filter(e=>e.textContent.includes('barangay center'));return notes.every(e=>/Approximate: barangay center \(.*\)\. Call ahead/.test(e.textContent)) && [...document.querySelectorAll('[data-act="approx-info"]')].every(b=>document.getElementById(b.getAttribute('aria-controls')) && b.hasAttribute('aria-expanded'));});
      fail('P0: short approximate note and accessible disclosure',approx,'display-case note, explanation hidden until requested');
      for (const [name, m, portrait] of steps) { R[`${k}-${name}`] = m; assertM(`${k}/${name}`, m, portrait); }
    } catch (e) { fail(`${k}: harness error`, false, e.message.slice(0, 200)); } finally { if (ctx) { for (const pg of ctx.pages()) await pg.close().catch(() => {}); await ctx.close().catch(() => {}); } if (b) await b.close().catch(() => {}); }
  }
  // P1: true first-load portrait device contexts, then both rotation cycles.
  for (const [engine,width,height] of [['webkit',834,1194],['webkit',820,1180],['webkit',1024,1366],['chromium',390,844]]) {
    let b,ctx;
    try {
      b=await pw[engine].launch();
      ctx=await b.newContext({...pw.devices['iPad Pro 11'],viewport:{width,height},isMobile:true,hasTouch:true});
      const p=await ctx.newPage();
      await p.addInitScript(()=>{
        let library;
        Object.defineProperty(window,'maplibregl',{configurable:true,get:()=>library,set(value){
          library=value;
          const Original=value.Map;
          value.Map=class extends Original {constructor(...args){super(...args);window.__regMap=this;}};
        }});
      });
      await p.goto(base+'?show=hd,tbdots,hospitals,laboratories,blood,ambulance');
      await p.waitForFunction(()=>window.__regMap && window.__regMap.loaded());
      await p.waitForTimeout(7000);
      const sides=async tag=>{
        for(const [side,id] of [['l','centers'],['r','details']]) {
          await p.evaluate(()=>window.dispatchEvent(new Event('lc:close-drawers')));
          await p.locator('#lc-tab-'+side).tap(); await p.waitForTimeout(400);
          const ok=await p.locator('#lc-'+id).evaluate((e,side)=>{
            const r=e.getBoundingClientRect(),a=document.querySelector('#lc-app').getBoundingClientRect();
            return e.classList.contains('atl-open') && e.dataset.side===side && !e.style.left && !e.style.right && !e.style.transform &&
              (side==='r' ? r.x+r.width/2>a.x+a.width/2 : r.x+r.width/2<a.x+a.width/2);
          },side);
          fail(`P1/${engine}/${width}/${tag}/${side}: correct drawer half`,ok,'device emulation');
        }
      };
      const tabOrientation=await p.locator('#lc-tab-l').evaluate(e=>{const t=getComputedStyle(e),label=getComputedStyle(e.querySelector('span')),m=new DOMMatrix(t.transform);return label.writingMode==='vertical-rl' && m.a>0 && m.d>0 && getComputedStyle(e.querySelector('svg')).transform!=='none';});
      fail(`P1/${engine}/${width}: Centers tab label upright, chevron inward`,tabOrientation,'same label direction as Filters');
      await sides('first-load');
      await p.screenshot({path:path.join(out,`p1-${engine}-${width}-portrait-first-filters.png`)});
      for(let cycle=0;cycle<2;cycle++) {
        await p.setViewportSize({width:height,height:width});
        await p.evaluate(()=>dispatchEvent(new Event('orientationchange'))); await p.waitForTimeout(500);
        await p.setViewportSize({width,height});
        await p.evaluate(()=>dispatchEvent(new Event('orientationchange'))); await p.waitForTimeout(500);
        await sides('rotation-'+cycle);
      }
      // r9: More services chips exist only after the drawer is opened; activate every tested type first (loads their data)
      if ((await p.locator('#lc-tab-r').getAttribute('aria-expanded'))!=='true') { await p.locator('#lc-tab-r').tap({timeout:5000}).catch(()=>{}); await p.waitForTimeout(600); }
      await p.locator('#lc-more-services').evaluate(e=>{e.open=true;});
      for (const t of ['tbdots','hospitals','laboratories','blood','ambulance']) { const chip=p.locator('#lc-show .lc-chip[data-type="'+t+'"], #lc-show button[data-type="'+t+'"]').first(); if (await chip.count() && (await chip.getAttribute('aria-pressed'))!=='true') { await chip.tap().catch(()=>{}); await p.waitForTimeout(2500); } }
      await p.evaluate(()=>{window.dispatchEvent(new Event('lc:close-drawers'));window.__regMap.jumpTo({center:[121.03,14.58],zoom:16});});
      await p.waitForTimeout(5000);
      const counts=await p.evaluate(()=>{
        const map=window.__regMap,bounds=map.getBounds();
        return {duringMove:window.__lcStats.duringMove,counts:[...document.querySelectorAll('#lc-show button[data-type]')].map(b=>({type:b.dataset.type,text:b.querySelector('.lc-show-count')?.textContent})),bounds:bounds.toArray()};
      });
      // Independent scope from the rendered unique-card list, with all tested services active.
      const scope=await p.locator('#lc-count').innerText();
      await p.locator('#lc-tab-r').tap();
      await p.locator('#lc-more-services').evaluate(e=>e.open=true);
      await p.screenshot({path:path.join(out,`p1-${engine}-${width}-local-counts.png`)});
      const listCount=Number((scope.match(/[\d,]+/)||['0'])[0].replaceAll(',',''));
      const totals={tbdots:2097,hospitals:1358,laboratories:4427,blood:103,ambulance:160};
      for(const [type,total] of Object.entries(totals)) {
        const text=counts.counts.find(c=>c.type===type)?.text;
        const count=Number((text||'').replaceAll(',',''));
        fail(`P1/${engine}/${width}/${type}: local unique-card count`,!!text && Number.isFinite(count) && count!==total && count<total,{text,total,listCount,scope});
      }
      fail(`P1/${engine}/${width}: no work during move`,counts.duringMove===0,counts.duringMove);
    } catch(e) {fail(`P1/${engine}/${width}: harness error`,false,e.message);}
    finally {if(ctx) await ctx.close();if(b) await b.close();}
  }
  // P2: real iPhone profile emulation, never a physical-device claim.
  { let b,ctx;
    try {
      b=await pw.webkit.launch();
      ctx=await b.newContext({...pw.devices['iPhone 13'],viewport:{width:390,height:844},isMobile:true,hasTouch:true});
      const p=await ctx.newPage();
      await p.goto(base+'?show=hd');
      await p.waitForFunction(()=>document.querySelector('#lc-list .lc-rn'));
      await p.waitForTimeout(1200);
      await p.locator('#lc-tab-r').tap();
      await p.locator('#lc-more-services').evaluate(e=>e.open=true);
      await p.waitForFunction(()=>document.querySelector('#lc-show button[data-type="ambulance"] .lc-show-count')?.textContent);
      fail('P2: real counts before optional loads',await p.locator('#lc-show').evaluate(e=>!e.textContent.includes('Load to count') && [...e.querySelectorAll('button[data-type]')].filter(b=>['yakap','gamot','tbdots','assist-local','hospitals','laboratories','blood','ambulance'].includes(b.dataset.type)).every(b=>/^[\d,]+ national$/.test(b.querySelector('.lc-show-count').textContent))),'national scope explicitly labeled');
      await p.locator('#lc-tab-l').tap();
      fail('P2: phone Centers >= 80vw with readable names',await p.locator('#lc-centers').evaluate(e=>e.getBoundingClientRect().width>=innerWidth*.8 && [...e.querySelectorAll('.lc-rn')].some(n=>n.getBoundingClientRect().width>=60)),'390x844 WebKit iPhone emulation');
      await p.screenshot({path:path.join(out,'p2-iphone-centers.png')});
      await p.locator('#lc-list .lc-open').first().tap();
      await p.waitForTimeout(1200);
      fail('P2: no visible ISO date in opened card',! /\d{4}-\d{2}-\d{2}/.test(await p.locator('#lc-card').innerText()),'long American English dates');
      await p.goto(base+'?show=hd');
      await p.setViewportSize({width:844,height:390});
      await p.evaluate(()=>dispatchEvent(new Event('orientationchange')));
      await p.waitForTimeout(2500);
      const landscape=await p.evaluate(()=>({hero:document.querySelector('.lc-hero').getBoundingClientRect().height,map:document.querySelector('#lc-map').getBoundingClientRect().height,about:document.querySelector('#lc-about-tool').getBoundingClientRect().top,closed:!document.querySelector('#lc-app .atl-open'),overflow:document.documentElement.scrollWidth>innerWidth,tabs:[...document.querySelectorAll('#lc-tab-l,#lc-tab-r')].every(e=>{const r=e.getBoundingClientRect();return r.width>=44&&r.height>=44&&r.bottom<=innerHeight&&r.top>=0;})}));
      fail('P2: landscape slim hero',landscape.hero<=56,landscape);
      fail('P2: landscape map >= 70vh',landscape.map>=390*.7,landscape);
      fail('P2: landscape closed drawers and reachable tabs',landscape.closed&&landscape.tabs,landscape);
      fail('P2: landscape About below first viewport, no overflow',landscape.about>=390&&!landscape.overflow,landscape);
      await p.screenshot({path:path.join(out,'p2-iphone-landscape.png')});
    }catch(e){fail('P2: harness error',false,e.message);}
    finally{if(ctx)await ctx.close();if(b)await b.close();}
  }
  // baseline comparison (pixel diff via python PIL, informational flag > 35%)
  if (prev && fs.existsSync(path.join(root, prev))) {
    R.prev = prev; R.pixelDiff = {};
    const { execFileSync } = require('child_process');
    for (const f of R.shots) { const a = path.join(root, prev, f), bb = path.join(out, f); if (!fs.existsSync(a)) continue; try { R.pixelDiff[f] = Number(execFileSync('python3', ['-c', 'import sys;from PIL import Image,ImageChops;a=Image.open(sys.argv[1]).convert("RGB");b=Image.open(sys.argv[2]).convert("RGB").resize(a.size);d=ImageChops.difference(a,b).convert("L").point(lambda v:255 if v>24 else 0);print(round(100*sum(1 for v in d.getdata() if v)/(a.size[0]*a.size[1]),1))', a, bb]).toString().trim()); } catch (e) { R.pixelDiff[f] = 'err'; } }
    const pj = path.join(root, prev, 'report.json'); if (fs.existsSync(pj)) { const P = JSON.parse(fs.readFileSync(pj)); const pf = new Set(P.checks.filter(c => !c.ok).map(c => c.name)); R.newFailuresVsPrev = R.checks.filter(c => !c.ok && !pf.has(c.name)).map(c => c.name); }
  }
  R.failed = R.checks.filter(c => !c.ok).map(c => `${c.name} :: ${c.detail}`); fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(R, null, 1));
  console.log(`checks ${R.checks.length}, failed ${R.failed.length}`); R.failed.forEach(f => console.log('FAIL', f.slice(0, 200)));
  process.exitCode = R.failed.length ? 1 : 0;
})();
