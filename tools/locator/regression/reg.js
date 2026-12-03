require('./guard.js');
// usage: node reg.js <url> <round> [prevRound]   WebKit, touch, iPad 1180x820 <-> 820x1180, Light+Dark, rotation cycle, panel open/closed.
const pw = require('playwright'), fs = require('fs'), path = require('path'), os = require('os');
const [base, round, prev] = process.argv.slice(2);
const root = path.join(os.homedir(), 'Downloads/Dialysis Locator/preview/regression'); const out = path.join(root, round); fs.mkdirSync(out, { recursive: true });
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
    const panel = q('#lc-panel, [data-testid="locator-details-panel"]'); const bar = document.querySelector('[data-testid="locator-details-panel"] .lc-panel-actions, .lc-panel-actions'); const acts = bar ? [...bar.children].filter(e => e.getClientRects().length) : []; const actBottom = acts.length ? Math.max(...acts.map(e => e.getBoundingClientRect().bottom)) : null; const actWrap = acts.filter(e => e.scrollWidth > e.clientWidth + 1 || e.getBoundingClientRect().height > 70).map(e => e.textContent.trim().slice(0, 16));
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
  for (const theme of ['dark', 'light']) {
    let b, ctx; const k = theme;
    try {
      b = await pw.webkit.launch(); ctx = await b.newContext({ viewport: { width: 1180, height: 820 }, hasTouch: true, deviceScaleFactor: 2, colorScheme: theme });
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
      for (const [name, m, portrait] of steps) { R[`${k}-${name}`] = m; assertM(`${k}/${name}`, m, portrait); }
    } catch (e) { fail(`${k}: harness error`, false, e.message.slice(0, 200)); } finally { if (ctx) { for (const pg of ctx.pages()) await pg.close().catch(() => {}); await ctx.close().catch(() => {}); } if (b) await b.close().catch(() => {}); }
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
