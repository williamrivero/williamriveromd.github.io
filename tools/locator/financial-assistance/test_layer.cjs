/* Lifecycle regression checks: no browser/framework dependency. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const repo = path.resolve(__dirname, '../../..');
const data = path.join(repo, 'kidney-care/data/financial-assistance');
const requests = [], layers = new Map([['clusters', {}]]), sources = new Map(), images = new Set();
const nodes = Object.create(null), events = Object.create(null), credits = Object.create(null);
function node() { return { hidden: false, dataset: {}, attributes: {}, textContent: '',
  setAttribute(k, v) { this.attributes[k] = v; }, addEventListener(k, fn) { this[k] = fn; },
  appendChild() {}, querySelector() { return null; } }; }
['lc-layers'].forEach(id => nodes[id] = node());
let area = [120.8, 14.3, 121.3, 14.9], callback;
const map = {
  on(type, id, handler) { if (typeof id === 'function') events[type] = id; else events[type + ':' + id] = handler; },
  getLayer(id) { return layers.get(id); }, getSource(id) { return sources.get(id); },
  addSource(id, value) { assert.equal(value.cluster, true); sources.set(id, { ...value, setData(value) { this.data = value; } }); },
  removeSource(id) { sources.delete(id); }, removeLayer(id) { layers.delete(id); },
  addLayer(value, before) { assert.equal(before, 'clusters'); layers.set(value.id, value); },
  hasImage(id) { return images.has(id); }, addImage(id) { images.add(id); },
  getBounds() { return { getWest: () => area[0], getSouth: () => area[1], getEast: () => area[2], getNorth: () => area[3] }; }
};
const document = { readyState: 'complete', getElementById: id => nodes[id] || null, createElement() { const element = node(); Object.defineProperty(element, 'innerHTML', { set(html) { for (const match of html.matchAll(/id="([^"]+)"/g)) nodes[match[1]] = node(); } }); return element; } };
const context = { document, AbortController, MutationObserver: class { observe() {} },
  window: { RCMLocator: { financialAssistance: true, onLayers(fn) { callback = fn; fn(map); }, setOverlayCredit(k, v) { credits[k] = v; } } },
  async fetch(url, opts) {
    assert.equal(opts.signal.aborted, false); requests.push(url);
    return { ok: true, json: async () => JSON.parse(fs.readFileSync(path.join(data, path.basename(url)), 'utf8')) };
  } };
vm.runInNewContext(fs.readFileSync(path.join(repo, 'assets/locator-financial-assistance.js'), 'utf8'), context);
async function settle() { await new Promise(resolve => setImmediate(resolve)); }
(async () => {
  assert.equal(requests.length, 0, 'off by default: zero manifest/shard requests');
  assert.equal(sources.size, 0);
  const normalFetch = context.fetch;
  let release, signal;
  context.fetch = (url, options) => { requests.push(url); signal = options.signal;
    return new Promise(resolve => { release = () => resolve({ ok: true,
      json: async () => JSON.parse(fs.readFileSync(path.join(data, 'manifest.json'), 'utf8')) }); }); };
  const delayedToggle = nodes['lc-fa-toggle'].click();
  assert.match(nodes['lc-fa-status'].textContent, /Loading/);
  await nodes['lc-fa-toggle'].click();
  assert.equal(signal.aborted, true, 'opt-out aborts the pending request');
  release(); await delayedToggle; await settle();
  assert.equal(sources.size, 0, 'late response cannot re-enable a disabled layer');
  assert.equal(credits['financial-assistance'], null);
  context.fetch = normalFetch;
  await nodes['lc-fa-toggle'].click(); await settle();
  assert.equal(nodes['lc-fa-toggle'].attributes['aria-checked'], 'true');
  assert.equal(requests[0].endsWith('/manifest.json'), true);
  assert.equal(requests.some(url => url.includes('/120-16.')), false, 'NCR view does not load Benguet shard');
  assert.equal(sources.get('financial-assistance').data.features.length, 24);
  assert.equal(layers.has('fa-points'), true);
  assert.match(credits['financial-assistance'], /Snapshot 2026-12-02/);
  await nodes['lc-fa-toggle'].click();
  assert.equal(sources.size, 0); assert.equal(layers.has('fa-points'), false);
  assert.equal(credits['financial-assistance'], null);
  const warmRequests = requests.length, start = performance.now();
  await nodes['lc-fa-toggle'].click(); await settle();
  assert.equal(requests.length, warmRequests, 'cached toggle makes no fetch');
  const warmMs = performance.now() - start;
  assert.ok(warmMs < 200, 'mocked cached toggle meets 200 ms budget');
  // Reinstall after an external appearance/style change, without refetching cached data.
  sources.clear(); ['fa-points', 'fa-count', 'fa-clusters'].forEach(id => layers.delete(id)); images.clear();
  callback(map); await settle();
  assert.equal(requests.length, warmRequests); assert.equal(layers.has('fa-points'), true);
  area = [120.4, 16.2, 120.8, 16.6]; events.moveend(); await settle();
  assert.equal(sources.get('financial-assistance').data.features.length, 1);
  assert.equal(sources.get('financial-assistance').data.features[0].properties.type, 'pcso');
  assert.match(nodes['lc-fa-status'].textContent, /Benguet only/);
  // A disabled layer must ignore further viewport movements.
  area = [120.8, 14.3, 121.3, 14.9];
  await nodes['lc-fa-toggle'].click();
  const before = requests.length; events.moveend(); await settle();
  assert.equal(requests.length, before, 'disabled movement makes no requests');
  console.log(`PASS: zero-load opt-out, geographic loading, clustering/order, credits, removal, cached toggle (${warmMs.toFixed(2)} ms mocked), style restore, viewport refresh, abort/late-response protection.`);
})().catch(error => { console.error(error); process.exitCode = 1; });
