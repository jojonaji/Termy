// Run: node worker/worker.test.mjs   (no network, no Cloudflare account needed)
import worker from './index.js';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const lockedHtml = readFileSync(new URL('../shared/locked.html', import.meta.url), 'utf8');
class KV { constructor() { this.m = new Map(); } async get(k, t) { const v = this.m.get(k); if (v === undefined) return null; return t === 'json' ? JSON.parse(v) : v; } async put(k, v) { this.m.set(k, v); } async delete(k) { this.m.delete(k); } }
const ASSETS = { fetch: async (req) => { const p = new URL(req.url).pathname; if (p === '/locked.html') return new Response(lockedHtml, { headers: { 'content-type': 'text/html' } }); return new Response('ASSET ' + p, { status: 200 }); } };
const mkEnv = (extra = {}) => ({ ASSETS, GATE: new KV(), ADMIN_KEY: 'k'.repeat(40), ...extra });
const H = (o = {}) => ({ accept: 'text/html', ...o });
const call = (env, path, init = {}) => worker.fetch(new Request('https://t.example' + path, init), env, {});
const admin = (env, body) => call(env, '/api/admin/gate', { method: 'PUT', headers: { authorization: 'Bearer ' + env.ADMIN_KEY }, body: JSON.stringify(body) });
const sha = (s) => createHash('sha256').update(s).digest('hex');
let fails = 0; const ok = (n, c) => { console.log((c ? 'PASS ' : 'FAIL ') + n); if (!c) fails++; };
const gate = (o) => ({ v: 1, state: 'open', lockAt: null, requireCode: false, salt: 'sa', codes: [], message: '', ...o });
const salt = 'sa', code = 'ABCDE23456', hash = sha(salt + ':' + code);
const cookieOf = (r) => (r.headers.get('set-cookie') || '').split(';')[0];

// 1. not set up: plain site
let env = { ASSETS }; let r = await call(env, '/login', { headers: H() }); ok('no KV: passes through', (await r.text()) === 'ASSET /login');
// 2. KV empty: static gate.json
env = mkEnv(); r = await call(env, '/gate.json'); ok('empty KV: static gate.json', (await r.text()) === 'ASSET /gate.json');
r = await call(env, '/login', { headers: H() }); ok('empty KV: site opens', (await r.text()) === 'ASSET /login');
// 3. admin auth
r = await admin({ ...env, ADMIN_KEY: undefined }, gate()); ok('no ADMIN_KEY: 503', r.status === 503);
r = await call(env, '/api/admin/gate', { method: 'PUT', headers: { authorization: 'Bearer nope' }, body: '{}' }); ok('wrong key: 401', r.status === 401);
r = await call(env, '/api/admin/gate', { method: 'PUT', headers: {}, body: '{}' }); ok('no key: 401', r.status === 401);
r = await admin(env, { v: 1, state: 'weird', codes: [] }); ok('bad state: 400', r.status === 400);
r = await admin(env, gate({ codes: [{ h: 'short' }] })); ok('bad code hash: 400', r.status === 400);
r = await admin(env, gate()); ok('valid gate saved', r.status === 200);
r = await call(env, '/gate.json'); let j = await r.json(); ok('public gate has server flag, no salt or codes', j.server === true && j.salt === undefined && j.codes === undefined);
// 4. locked
await admin(env, gate({ state: 'locked', message: 'Back soon' }));
r = await call(env, '/app', { headers: H() }); let t = await r.text(); ok('locked: page request gets lock page (403)', r.status === 403 && t.includes("q.get('why')||'locked'") && r.headers.get('cache-control') === 'no-store');
r = await call(env, '/assets/app.js'); ok('locked: other files 403', r.status === 403);
for (const p of ['/locked.html', '/gate.json', '/hq/', '/api/check']) { r = await call(env, p, { headers: H() }); ok('locked: ' + p + ' stays reachable', r.status !== 403); }
r = await call(env, '/sw.js'); ok('locked: normal sw.js', (await r.text()) === 'ASSET /sw.js');
j = await (await call(env, '/api/check')).json(); ok('check says locked', j.ok === false && j.why === 'locked');
// 5. wiped and expired serve the self-destruct service worker
await admin(env, gate({ state: 'wiped' })); r = await call(env, '/sw.js'); t = await r.text(); ok('wiped: self-destruct sw.js', t.includes('unregister()') && r.headers.get('cache-control') === 'no-cache');
await admin(env, gate({ lockAt: new Date(Date.now() - 1000).toISOString() })); r = await call(env, '/app', { headers: H() }); t = await r.text(); ok('expired: lock page says expired', r.status === 403 && t.includes("||'expired'"));
r = await call(env, '/sw.js'); ok('expired: self-destruct sw.js', (await r.text()).includes('unregister()'));
await admin(env, gate({ lockAt: new Date(Date.now() + 60000).toISOString() })); r = await call(env, '/app', { headers: H() }); ok('future expiry: still open', (await r.text()) === 'ASSET /app');
// 6. invite codes limited to 2 devices
await admin(env, gate({ requireCode: true, codes: [{ h: hash, label: 'Tester', revoked: false, max: 2 }] }));
r = await call(env, '/login', { headers: H() }); t = await r.text(); ok('codes: no cookie gets code page (401)', r.status === 401 && t.includes("||'code'"));
r = await call(env, '/assets/app.js'); ok('codes: non-page files not blocked', r.status === 200);
const post = (c, ck, ip) => call(env, '/api/redeem', { method: 'POST', headers: { cookie: ck || '', 'cf-connecting-ip': ip || '1.1.1.1' }, body: JSON.stringify({ code: c }) });
r = await post('WRONG-12345'); ok('codes: wrong code 403', r.status === 403);
r = await post('abcde-23456'); const c1 = cookieOf(r); ok('codes: device 1 redeems, gets HttpOnly cookie', r.status === 200 && c1.startsWith('tg=') && r.headers.get('set-cookie').includes('HttpOnly') && r.headers.get('set-cookie').includes('Secure'));
r = await call(env, '/login', { headers: H({ cookie: c1 }) }); ok('codes: device 1 opens the app', (await r.text()) === 'ASSET /login');
j = await (await call(env, '/api/check', { headers: { cookie: c1 } })).json(); ok('codes: check ok for device 1', j.ok === true);
r = await post('ABCDE23456', c1); ok('codes: same device can redeem again', r.status === 200);
r = await post('ABCDE23456', '', '2.2.2.2'); const c2 = cookieOf(r); ok('codes: device 2 redeems', r.status === 200 && c2 !== c1);
r = await post('ABCDE23456', '', '3.3.3.3'); j = await r.json(); ok('codes: device 3 refused (limit 2)', r.status === 403 && j.why === 'limit');
let a = await (await call(env, '/api/admin/gate', { headers: { authorization: 'Bearer ' + env.ADMIN_KEY } })).json(); ok('admin sees 2 devices on the code', a.devices[hash] === 2);
// revoke
await admin(env, gate({ requireCode: true, codes: [{ h: hash, label: 'Tester', revoked: true, max: 2 }] }));
r = await call(env, '/login', { headers: H({ cookie: c1 }) }); ok('revoked code locks its devices at once', r.status === 401);
j = await (await call(env, '/api/check', { headers: { cookie: c1 } })).json(); ok('check says code revoked', j.ok === false);
// reset devices then restore
await admin(env, gate({ requireCode: true, codes: [{ h: hash, label: 'Tester', revoked: false, max: 2 }] }));
r = await call(env, '/api/admin/devices/reset', { method: 'POST', headers: { authorization: 'Bearer ' + env.ADMIN_KEY }, body: JSON.stringify({ h: hash }) }); j = await r.json(); ok('admin can reset devices', j.cleared === 2);
r = await call(env, '/login', { headers: H({ cookie: c1 }) }); ok('after reset the old device must redeem again', r.status === 401);
r = await post('ABCDE23456', '', '4.4.4.4'); ok('after reset a new device can redeem', r.status === 200);
// forged cookie
r = await call(env, '/login', { headers: H({ cookie: 'tg=forgedforgedforgedforged' }) }); ok('forged cookie rejected', r.status === 401);
// brute force
let last; for (let i = 0; i < 22; i++) last = await post('BADCODE' + String(i).padStart(3, '0'), '', '9.9.9.9'); ok('brute force slowed (429)', last.status === 429);
// expired code
await admin(env, gate({ requireCode: true, codes: [{ h: hash, label: 'Tester', revoked: false, max: 2, exp: new Date(Date.now() - 1000).toISOString() }] }));
r = await post('ABCDE23456', '', '5.5.5.5'); ok('expired code refused', r.status === 403);
// KV failure falls back to the static site
const broken = { ASSETS, GATE: { get: async () => { throw new Error('kv down'); } }, ADMIN_KEY: 'x' };
const fresh = (await import('./index.js?fresh')).default; r = await fresh.fetch(new Request('https://t.example/login', { headers: H() }), broken, {}); ok('KV error: site still served', (await r.text()) === 'ASSET /login');
console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
