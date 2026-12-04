'use strict';
// Harness guard: tracks every browser/context/page this process opens, closes them all
// on normal exit, errors, signals and an internal time limit (KC_TIMEOUT_MS, default 480000).
const pw = require('playwright');
const browsers = new Set(), contexts = new Set();
let closing = null;
async function closeAll() {
  if (closing) return closing;
  closing = (async () => {
    for (const c of [...contexts]) { try { for (const p of c.pages()) await p.close({ runBeforeUnload: false }).catch(() => {}); await c.close().catch(() => {}); } catch (e) {} }
    for (const b of [...browsers]) { try { await b.close().catch(() => {}); } catch (e) {} }
  })();
  return closing;
}
for (const t of [pw.chromium, pw.webkit]) {
  const lp = t.launchPersistentContext.bind(t), l = t.launch.bind(t);
  t.launchPersistentContext = async (...a) => { const c = await lp(...a); contexts.add(c); c.on('close', () => contexts.delete(c)); return c; };
  t.launch = async (...a) => { const b = await l(...a); browsers.add(b); b.on('disconnected', () => browsers.delete(b));
    const nc = b.newContext.bind(b); b.newContext = async (...x) => { const c = await nc(...x); contexts.add(c); c.on('close', () => contexts.delete(c)); return c; }; return b; };
}
const limit = Number(process.env.KC_TIMEOUT_MS || 480000);
const timer = setTimeout(async () => { console.error('[guard] time limit reached, closing browsers cleanly'); await closeAll(); process.exit(124); }, limit);
timer.unref();
process.on('beforeExit', async () => { await closeAll(); });
for (const s of ['SIGINT', 'SIGTERM']) process.on(s, async () => { await closeAll(); process.exit(130); });
process.on('uncaughtException', async e => { console.error(e); await closeAll(); process.exit(1); });
process.on('unhandledRejection', async e => { console.error(e); await closeAll(); process.exit(1); });
module.exports = { closeAll };
