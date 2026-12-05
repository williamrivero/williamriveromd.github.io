import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import { humanCheck } from '../functions-lib/reviews.js';
import * as reviews from '../functions/api/reviews.js';
import * as feedback from '../functions/api/physician-feedback.js';
import * as certs from '../functions/api/certs.js';
import * as reviewAdmin from '../functions/api/reviews/admin.js';
import * as certAdmin from '../functions/api/certs/admin.js';
import * as feedbackAdmin from '../functions/api/physician-feedback/admin.js';
const sql = new DatabaseSync(':memory:');
const d = { prepare(query) { let args = []; return { bind(...a) { args = a; return this; }, async run() { const r = sql.prepare(query).run(...args); return {meta:{changes:Number(r.changes)}}; }, async first() { return sql.prepare(query).get(...args) || null; }, async all() { return {results:sql.prepare(query).all(...args)}; } }; }, async batch(statements) { return Promise.all(statements.map(s => s.run())); } };
const env = {REVIEWS_DB:d, REVIEWS_ADMIN_TOKEN:'local-test', TURNSTILE_SECRET:'test', RESEND_API_KEY:'fake', ALERT_EMAIL:'test@example.invalid'};
const alerts = [];
const originalFetch = globalThis.fetch;
globalThis.fetch = async (url, options) => {
 if (String(url).includes('resend.com')) { alerts.push(JSON.parse(options.body)); return Response.json({ok:true}); }
 const token = options.body.get('response');
 if (token === 'unreachable') throw new Error('offline');
 return Response.json(token === 'pass' ? {success:true} : {success:false,'error-codes':[token]});
};
let n = 0;
async function call(mod, body, {ip='one', query='', auth=false, get=false}={}) {
 const request = new Request('https://preview.invalid/api' + query,{method:get?'GET':'POST',headers:{'content-type':'application/json','cf-connecting-ip':ip,...(auth?{authorization:'Bearer local-test'}:{})},...(!get?{body:JSON.stringify(body)}:{})});
 const response = await mod[get?'onRequestGet':'onRequestPost']({env,request,waitUntil:()=>{}});
 return {status:response.status,body:await response.json()};
}
function ok(condition) { assert.ok(condition); n++; }
try {
 const req = new Request('https://preview.invalid');
 for (const [token,err,status] of [[null,null,'unverified'],[null,'110200','unverified'],['pass',null,'verified'],['pass','timeout','unverified'],['invalid-input-response','timeout','rejected'],['timeout-or-duplicate',null,'rejected'],['invalid-input-secret',null,'unverified'],['missing-input-secret',null,'unverified'],['unreachable',null,'unverified']]) ok((await humanCheck(req,env,token,err)).status===status);
 ok((await humanCheck(req,{},null,'timeout')).status==='verified');
 const review = {stars:5,elapsed:3000,ts_err:'timeout'};
 ok((await call(reviews,review)).status===200);
 ok((await call(reviews,review)).body.error==='limit');
 const stored=sql.prepare('SELECT * FROM reviews').get(); ok(stored.ts_status==='unverified' && stored.ts_err==='timeout' && stored.status==='pending');
 ok(alerts.some(a=>a.text.includes('unverified (timeout)')));
 ok((await call(reviews,{...review,turnstile:'invalid-input-response'},{ip:'reject'})).body.error==='human_check');
 ok((await call(reviews,{...review,turnstile:'invalid-input-secret'},{ip:'bad-secret'})).status===200);
 for(let i=0;i<3;i++) ok((await call(reviews,{...review,ts_err:null,turnstile:'pass'},{ip:'verified'})).status===200);
 ok((await call(reviews,{...review,ts_err:null,turnstile:'pass'},{ip:'verified'})).body.error==='limit');
 ok((await call(reviews,{...review,elapsed:1},{ip:'fast'})).body.error==='too_fast');
 ok((await call(reviews,{...review,comment:'https://spam.invalid'},{ip:'link'})).body.error==='links');
 ok((await call(reviews,{...review,website:'spam'},{ip:'honey'})).body.ok);
 const pf={setting:'Clinic',respondent:'Patient',overall:5,elapsed:3000,ts_err:'load-error'};
 for(let i=0;i<3;i++) ok((await call(feedback,{...pf,ts_err:null,turnstile:'pass'},{ip:'verified'})).body.ok);
 ok((await call(feedback,pf,{ip:'feedback'})).body.ok);
 ok((await call(feedback,pf,{ip:'feedback'})).body.error==='limit');
 ok(sql.prepare("SELECT ts_status FROM physician_feedback WHERE ts_status='unverified'").get().ts_status==='unverified');
 const cert={name:'Test Learner',track:'Test Track',exam:'test-final-exam',score:8,total:10,ts_err:'timeout'};
 const pending=await call(certs,cert,{ip:'cert'}); ok(pending.body.status==='pending' && !!pending.body.code);
 ok((await call(certs,{}, {get:true,query:'?c='+pending.body.code})).body.status==='pending');
 ok((await call(certs,{}, {get:true,query:'?stats=1'})).body.issued===0);
 ok((await call(certAdmin,{action:'restore',codes:[pending.body.code]},{auth:true})).body.ok);
 ok(sql.prepare('SELECT status FROM certificates').get().status==='pending');
 ok((await call(certAdmin,{action:'approve',codes:[pending.body.code]},{auth:true})).body.ok);
 ok((await call(certs,{}, {get:true,query:'?c='+pending.body.code})).body.status==='valid');
 ok((await call(certs,cert,{ip:'cert-again'})).body.status==='valid');
 for(let i=0;i<17;i++) ok((await call(reviews,review,{ip:'cap'+i})).body.ok);
 ok((await call(feedback,pf,{ip:'cap-overflow'})).body.error==='limit');
 ok(sql.prepare("SELECT COUNT(*) n FROM human_submissions WHERE ts_status='unverified'").get().n===20);
 // Filters apply on the server, and cleanup cannot remove approved records.
 ok((await call(reviewAdmin,{}, {auth:true,get:true,query:'?status=all&human=unverified'})).body.items.every(i=>i.ts_status==='unverified'));
 await call(reviewAdmin,{action:'approve',ids:[stored.id]},{auth:true});
 ok((await call(reviewAdmin,{action:'delete_unverified'}, {auth:true})).status===400);
 ok((await call(reviewAdmin,{action:'delete_unverified',confirm:true}, {auth:true})).body.ok);
 ok(sql.prepare('SELECT status FROM reviews WHERE id=?').get(stored.id).status==='approved');
 ok((await call(certAdmin,{action:'delete_unverified',confirm:true},{auth:true})).body.ok);
 ok(sql.prepare('SELECT status FROM certificates').get().status==='valid');
 await call(feedbackAdmin,{id:4,action:'read'},{auth:true});
 await call(feedbackAdmin,{action:'delete_unverified',confirm:true},{auth:true});
 ok(sql.prepare('SELECT status FROM physician_feedback WHERE id=4').get().status==='read');
 ok((await call(reviewAdmin,{action:'delete_unverified',confirm:true})).status===401);
 console.log(`PASS: ${n} human-check and API assertions (SQLite-backed D1 adapter).`);
} finally { globalThis.fetch=originalFetch; sql.close(); }
