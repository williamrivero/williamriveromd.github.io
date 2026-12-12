// Shared Cibus label database API (functions/api/cibus.js + cibus/admin.js) against an in-memory SQLite stand-in for D1.
// Run: node tests/cibus_api.test.mjs
import { DatabaseSync } from 'node:sqlite';
import * as pub from '../functions/api/cibus.js';
import * as adm from '../functions/api/cibus/admin.js';

function fakeD1() {
  const db = new DatabaseSync(':memory:');
  const stmt = (sql, args = []) => ({
    bind: (...a) => stmt(sql, a),
    run: async () => { const r = db.prepare(sql).run(...args); return { meta: { changes: r.changes } }; },
    first: async () => db.prepare(sql).get(...args) ?? null,
    all: async () => ({ results: db.prepare(sql).all(...args) }),
  });
  return { prepare: (sql) => stmt(sql), batch: async (list) => Promise.all(list.map((s) => s.run())) };
}
const env = { REVIEWS_DB: fakeD1(), REVIEWS_ADMIN_TOKEN: 'k'.repeat(20) };
let pass = 0, fail = 0;
function ok(c, m) { if (c) pass++; else { fail++; console.log('FAIL', m); } }
const req = (method, url, body, auth, ip = '1.2.3.4') => new Request('https://renalcarematters.com' + url, { method,
  headers: { 'content-type': 'application/json', 'cf-connecting-ip': ip, ...(auth ? { authorization: 'Bearer ' + auth } : {}) }, body: body ? JSON.stringify(body) : undefined });
const call = async (fn, r) => { const res = await fn({ request: r, env, waitUntil() {} }); return { s: res.status, j: await res.json(), h: res.headers }; };

const CODE = '4807770270017';
const good = { code: CODE, name: 'Lucky Me Beef 55 g', brand: 'Lucky Me', qty: '55 g', consent: true, elapsed: 9000,
  src_ing: 'photo', ingredients: 'Noodles (wheat flour, palm oil, salt, sodium polyphosphate), seasoning (salt, MSG, E102)',
  src_nf: 'photo', per100: false, serving_g: 55, vals: { kcal: 250, protein: 5, carb: 35, sugar: 2, fat: 10, sodium: 1260, potassium: null, phosphorus: 90 } };

let r = await call(pub.onRequestGet, req('GET', '/api/cibus?code=123'));
ok(r.s === 400, 'bad code rejected');
r = await call(pub.onRequestGet, req('GET', '/api/cibus?code=' + CODE));
ok(r.s === 200 && r.j.found === false, 'nothing yet');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', { ...good, consent: false }));
ok(r.s === 400 && r.j.error === 'consent', 'needs consent');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', { ...good, code: '4807770270018' }));
ok(r.j.error === 'code', 'check digit');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', { ...good, vals: { ...good.vals, sodium: 999999 } }));
ok(r.j.error === 'value' && r.j.field === 'sodium', 'absurd value');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', { ...good, src_ing: 'db', src_nf: 'sample' }));
ok(r.j.error === 'empty', 'database/sample values are not accepted as a reader label');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', { ...good, name: 'see www.spam.com' }));
ok(r.j.error === 'links', 'links refused');
r = await call(pub.onRequestPost, req('POST', '/api/cibus', good));
ok(r.s === 200 && r.j.ok, 'shared');
r = await call(pub.onRequestGet, req('GET', '/api/cibus?code=' + CODE));
ok(r.j.found === false, 'pending label is not public');
r = await call(adm.onRequestGet, req('GET', '/api/cibus/admin', null, 'wrong'.repeat(4)));
ok(r.s === 401, 'admin needs key');
r = await call(adm.onRequestGet, req('GET', '/api/cibus/admin?status=pending', null, env.REVIEWS_ADMIN_TOKEN));
ok(r.j.items.length === 1 && !('iph' in r.j.items[0]) && r.j.counts.pending === 1, 'admin lists pending, no ip hash');
const id = r.j.items[0].id;
r = await call(adm.onRequestPost, req('POST', '/api/cibus/admin', { action: 'edit', id, fields: { potassium: '150', name: 'Lucky Me! Beef na Beef 55 g' } }, env.REVIEWS_ADMIN_TOKEN));
ok(r.j.ok, 'edit');
r = await call(adm.onRequestPost, req('POST', '/api/cibus/admin', { action: 'approve', ids: [id] }, env.REVIEWS_ADMIN_TOKEN));
ok(r.j.ok, 'approve');
r = await call(pub.onRequestGet, req('GET', '/api/cibus?code=' + CODE));
ok(r.j.found && r.j.label.vals.potassium === 150 && r.j.label.vals.sodium === 1260 && r.j.label.name.includes('Beef na Beef') && r.j.label.servingG === 55 && !r.j.label.per100, 'approved label public with edits');
ok(r.j.label.ing.includes('polyphosphate') && /^\d{4}-\d\d-\d\d$/.test(r.j.label.reviewed), 'ingredients + reviewed date');
ok(!('iph' in r.j.label) && !('note' in r.j.label), 'no private fields');
// rate limit: 20 a day per connection
let last;
for (let i = 0; i < 20; i++) last = await call(pub.onRequestPost, req('POST', '/api/cibus', good, null, '9.9.9.9'));
ok(last.j.ok, '20th ok');
last = await call(pub.onRequestPost, req('POST', '/api/cibus', good, null, '9.9.9.9'));
ok(last.s === 429 && last.j.error === 'limit', '21st limited');
r = await call(adm.onRequestPost, req('POST', '/api/cibus/admin', { action: 'reject', ids: [id] }, env.REVIEWS_ADMIN_TOKEN));
r = await call(pub.onRequestGet, req('GET', '/api/cibus?code=' + CODE));
ok(r.j.found === false, 'rejected label hidden');
console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
