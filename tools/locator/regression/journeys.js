require('./guard.js');
'use strict';
// usage: node perf/journeys.js <url> <out.json>  -- 390px, 4x CPU, Slow 4G; time from navigation start to the tap on Call or Directions.
const { chromium } = require('playwright'); const fs = require('fs'), os = require('os'), path = require('path');
const [url, out] = process.argv.slice(2);
const UAM = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1';
const J = [['dialysis', '[data-testid="locator-qs-dialysis"]', ''], ['traveling', '[data-testid="locator-qs-travel"]', 'cebu'], ['primary', '[data-testid="locator-qs-primary"]', ''], ['financial', '[data-testid="locator-qs-financial"]', ''], ['transplant', '[data-testid="locator-qs-transplant"]', '']];
(async () => {
  const res = {};
  for (const [name, sel, q] of J.filter(j => !process.env.ONLY || process.env.ONLY.split(',').includes(j[0]))) {
    const ctx = await chromium.launchPersistentContext(fs.mkdtempSync(path.join(os.tmpdir(), 'kc-j-')), { channel: 'chrome', headless: false, viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, userAgent: UAM, ...(process.env.KC_GEO ? { geolocation: { latitude: 10.3157, longitude: 123.8854 }, permissions: ['geolocation'] } : {}) });
    const p = ctx.pages()[0]; const cdp = await ctx.newCDPSession(p); const r = { steps: [] };
    try {
      await cdp.send('Network.enable'); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 562.5, downloadThroughput: 1.4e6 / 8, uploadThroughput: .675e6 / 8, connectionType: 'cellular4g' });
      await p.addInitScript(() => { addEventListener('click', e => { const a = e.target.closest && e.target.closest('a.lc-call, a.lc-directions, [data-act="call"], [data-act="directions"], [data-testid="locator-tile-call"], [data-testid="locator-tile-directions"]'); if (a) { window.__tapAt = performance.now(); window.__tapKind = a.className + ' ' + (a.getAttribute('href') || '').slice(0, 30); e.preventDefault(); } }, true); });
      await p.goto(url + (name === 'financial' ? (url.includes('?') ? '&' : '?') + 'fa=1' : ''), { waitUntil: 'load', timeout: 120000 });
      const btn = p.locator(sel); await btn.waitFor({ state: 'visible', timeout: 20000 }); r.steps.push(['quick-start visible', Math.round(await p.evaluate(() => performance.now()))]);
      r.firstTapAt = Math.round(await p.evaluate(() => performance.now())); for (let k = 0; k < 14; k++) { await btn.tap({ position: { x: 20, y: 20 } }); await p.waitForTimeout(1500); if (name === 'dialysis' || await p.evaluate(() => !!location.search.match(/show=|fa=1.*show|assist/) )) { r.tapsNeeded = k + 1; break; } } r.hydratedByMs = Math.round(await p.evaluate(() => performance.now())); await p.waitForTimeout(800);
      if (q) { const box = p.locator('#lc-q'); if (await box.isVisible()) { await box.fill(q); await p.waitForTimeout(900); } }
      if (name === 'financial') { const c = p.locator('#lc-home-city'); await c.waitFor({ state: 'visible', timeout: 20000 }); const n = await c.locator('option').count(); for (let i = 1; i < n; i++) { await c.selectOption({ index: i }); await p.waitForTimeout(500); if (await p.locator('#lc-home-results a.lc-call, #lc-home-results a.lc-directions').count()) { r.city = await c.inputValue(); break; } } }
      if (name === 'primary') { await p.waitForFunction(() => [...document.querySelectorAll('#lc-list .lc-row')].some(r => /YAKAP|GAMOT|TB-DOTS/.test(r.innerText)), null, { timeout: 90000 }); r.steps.push(['yakap/gamot row visible', Math.round(await p.evaluate(() => performance.now()))]); }
      if (name !== 'financial' && !(await p.locator('#lc-list .lc-open').first().isVisible().catch(() => false))) { await p.locator('.atl-tab').filter({ hasText: /Centers/i }).first().tap({ timeout: 3000 }).then(() => { r.centersTabTapped = true; }).catch(() => { r.centersTabTapMissed = true; }); await p.waitForTimeout(800); }
      const row = p.locator('#lc-list .lc-open').first(); if (name !== 'financial' && await row.count()) { await row.tap(); await p.waitForTimeout(900); }
      const act = name === 'financial' ? p.locator('#lc-home-results a.lc-call').first() : p.locator('[data-testid="locator-tile-call"]:visible, a.lc-call:visible, a.lc-directions:visible, [data-act="call"]:visible, [data-act="directions"]:visible').first();
      r.steps.push(['before action wait', Math.round(await p.evaluate(() => performance.now()))]); await act.waitFor({ state: 'visible', timeout: 20000 }).catch(() => {}); r.steps.push(['after action wait', Math.round(await p.evaluate(() => performance.now()))]); if (await act.count()) { await act.tap({ timeout: 5000 }); await p.waitForTimeout(300); r.tapMs = await p.evaluate(() => window.__tapAt); r.kind = await p.evaluate(() => window.__tapKind); } else r.note = 'no Call/Directions action visible for first result';
    } catch (e) { r.error = e.message.slice(0, 160); } finally { res[name] = r; await p.close().catch(() => {}); await ctx.close().catch(() => {}); }
  }
  fs.writeFileSync(out, JSON.stringify(res, null, 1)); console.log(JSON.stringify(res));
})();
