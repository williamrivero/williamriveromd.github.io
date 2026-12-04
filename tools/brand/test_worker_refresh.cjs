/* Regression: changing identity must not clear offline downloads or progress. */
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
async function check(file, offline) {
  const text = fs.readFileSync(file, 'utf8');
  const block = text.match(/\/\* CARE-LOOP-REFRESH \*\/([\s\S]*?)\/\* \/CARE-LOOP-REFRESH \*\//)[1];
  const saved = new Map([['/clinical-page', 'downloaded content'], ['/images/app/dosis-192.png', 'old icon']]);
  const stores = new Map([['saved-progress', saved]]);
  let activate;
  const caches = {
    keys: async () => [...stores.keys()],
    open: async name => {
      if (!stores.has(name)) stores.set(name, new Map());
      const data = stores.get(name);
      return {match: async key => data.get(key), put: async (key, response) => data.set(key, response)};
    },
    delete: () => { throw new Error('Identity update deleted a cache'); }
  };
  vm.runInNewContext(block, {
    self: {addEventListener: (name, callback) => { assert.equal(name, 'activate'); activate = callback; }},
    caches,
    fetch: async () => { if (offline) throw new Error('no signal'); return new Response('new artwork'); }
  });
  let completion;
  activate({waitUntil: promise => completion = promise});
  await completion;
  assert.equal(saved.get('/clinical-page'), 'downloaded content');
  if (file.startsWith('drugs/')) {
    if (offline) assert.equal(saved.get('/images/app/dosis-192.png'), 'old icon');
    else assert.equal(await saved.get('/images/app/dosis-192.png').text(), 'new artwork');
  }
}
(async () => {
  for (const path of ['drugs/sw.js','guides/calc-sw.js','academy/schola-sw.js','paratus/paratus-sw.js']) {
    await check(path, false); await check(path, true);
  }
  console.log('All four identity updates preserve downloaded content online and offline.');
})().catch(error => { console.error(error); process.exitCode = 1; });
