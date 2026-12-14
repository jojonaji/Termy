/* Termy edge Worker: instant lock, link expiry and invite codes limited to a number of devices.
   Sits in front of the static site (assets binding "ASSETS"). Secrets and data are NOT in this file:
   - KV namespace binding "GATE" holds the live gate and the device lists
   - secret "ADMIN_KEY" (Cloudflare dashboard, Worker > Settings > Variables and Secrets) lets Termy HQ change the gate
   Safe by design: with no KV binding, or on any error, every request is passed straight to the static site. */

const EXEMPT = /^\/(locked(\.html)?|gate\.json|api\/|hq(\/|$)|assets\/mark\.png|apple-touch-icon|app\/(icon|apple-touch|manifest)|favicon)/;
const COOKIE = 'tg';
const MEM = { gate: null, at: 0, dev: new Map() };

export default {
  async fetch(req, env, ctx) {
    try { return await handle(req, env, ctx); } catch (e) { return env.ASSETS.fetch(req); }
  },
};

const json = (o, status = 200, extra = {}) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...extra } });
const norm = (c) => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
async function sha(s) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)); return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join(''); }
function eq(a, b) { a = String(a); b = String(b); if (a.length !== b.length) return false; let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0; }
function cookie(req, name) { const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|; )' + name + '=([A-Za-z0-9_-]+)')); return m ? m[1] : null; }

async function getGate(env, fresh) {
  if (!fresh && MEM.gate !== null && Date.now() - MEM.at < 8000) return MEM.gate;
  const g = await env.GATE.get('gate', 'json');
  MEM.gate = g || false; MEM.at = Date.now();
  return MEM.gate;
}
function lockWhy(g) {
  if (!g) return null;
  if (g.state === 'wiped') return 'wiped';
  if (g.state === 'locked') return 'locked';
  if (g.lockAt && Date.now() >= Date.parse(g.lockAt)) return 'expired';
  return null;
}
function codeOk(g, h) { const c = (g.codes || []).find((x) => x.h === h); return !!c && !c.revoked && !(c.exp && Date.now() >= Date.parse(c.exp)) ? c : null; }
async function deviceCode(env, id) {
  if (!id) return null;
  const hit = MEM.dev.get(id); if (hit && Date.now() - hit.at < 20000) return hit.v;
  const v = await env.GATE.get('d:' + id, 'json');
  MEM.dev.set(id, { v, at: Date.now() }); if (MEM.dev.size > 500) MEM.dev.clear();
  return v;
}
async function accessOk(env, g, req) { // does this browser hold a valid, un-revoked invite?
  const d = await deviceCode(env, cookie(req, COOKIE));
  return !!(d && codeOk(g, d.h));
}
const publicView = (g) => ({ v: 1, state: g.state, lockAt: g.lockAt || null, requireCode: !!g.requireCode, message: g.message || '', updated: g.updated || null, server: true });

async function lockPage(env, req, why, status) {
  const r = await env.ASSETS.fetch(new Request(new URL('/locked.html', req.url)));
  let t = await r.text();
  t = t.replace("q.get('why')||'locked'", "q.get('why')||'" + why + "'");
  return new Response(t, { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
}
const TOMB_SW = "// Termy removed: clears every cache and unregisters itself.\nself.addEventListener('install',()=>self.skipWaiting());\nself.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())await caches.delete(k);await self.registration.unregister();for(const c of await self.clients.matchAll({type:'window'}))c.navigate(c.url);})()));\n";

async function handle(req, env, ctx) {
  const url = new URL(req.url), p = url.pathname;
  if (!env.GATE) return env.ASSETS.fetch(req); // not set up yet: plain static site
  const g = await getGate(env);

  /* ---- public: what the app and the lock page read ---- */
  if (p === '/gate.json' && req.method === 'GET') {
    if (!g) return env.ASSETS.fetch(req);
    return json(publicView(g));
  }
  if (p === '/api/check' && req.method === 'GET') {
    if (!g) return json({ ok: true });
    const why = lockWhy(g); if (why) return json({ ok: false, why });
    if (g.requireCode && !(await accessOk(env, g, req))) return json({ ok: false, why: 'code' });
    return json({ ok: true });
  }
  if (p === '/api/redeem' && req.method === 'POST') {
    if (!g) return json({ ok: false, why: 'invalid' }, 404);
    const why = lockWhy(g); if (why) return json({ ok: false, why }, 403);
    const ip = req.headers.get('cf-connecting-ip') || 'x', ak = 'a:' + ip;
    const tries = +(await env.GATE.get(ak)) || 0; if (tries >= 20) return json({ ok: false, why: 'slow' }, 429);
    let body = {}; try { body = await req.json(); } catch (e) {}
    const code = norm(body.code), h = code.length >= 8 ? await sha((g.salt || '') + ':' + code) : '', rec = h && codeOk(g, h);
    if (!rec) { await env.GATE.put(ak, String(tries + 1), { expirationTtl: 3600 }); return json({ ok: false, why: 'invalid' }, 403); }
    let id = cookie(req, COOKIE);
    const devs = (await env.GATE.get('c:' + h, 'json')) || [];
    if (!id || !devs.includes(id)) {
      if (devs.length >= (rec.max || 2)) return json({ ok: false, why: 'limit' }, 403);
      id = id && /^[A-Za-z0-9_-]{20,}$/.test(id) ? id : [...crypto.getRandomValues(new Uint8Array(18))].map((x) => x.toString(36).padStart(2, '0')).join('');
      devs.push(id);
      await env.GATE.put('c:' + h, JSON.stringify(devs));
      await env.GATE.put('d:' + id, JSON.stringify({ h, at: Date.now() }));
      MEM.dev.delete(id);
    }
    return json({ ok: true }, 200, { 'set-cookie': `${COOKIE}=${id}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax` });
  }

  /* ---- staff only: Termy HQ ---- */
  if (p.startsWith('/api/admin/')) {
    if (!env.ADMIN_KEY) return json({ error: 'ADMIN_KEY is not set on the Worker', seen: Object.keys(env).map((k) => k + (typeof env[k] === 'string' ? ':str' + env[k].length : ':' + typeof env[k])) }, 503);
    const tok = (req.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
    if (!eq(tok, env.ADMIN_KEY)) return json({ error: 'unauthorized' }, 401);
    if (p === '/api/admin/gate' && req.method === 'GET') {
      const cur = (await getGate(env, true)) || null, counts = {};
      if (cur) for (const c of cur.codes || []) counts[c.h] = ((await env.GATE.get('c:' + c.h, 'json')) || []).length;
      return json({ gate: cur, devices: counts });
    }
    if (p === '/api/admin/gate' && req.method === 'PUT') {
      let n; try { n = await req.json(); } catch (e) { return json({ error: 'bad json' }, 400); }
      if (!n || n.v !== 1 || !['open', 'locked', 'wiped'].includes(n.state)) return json({ error: 'invalid gate' }, 400);
      if (n.lockAt && isNaN(Date.parse(n.lockAt))) return json({ error: 'invalid lockAt' }, 400);
      if (!Array.isArray(n.codes) || n.codes.some((c) => !/^[0-9a-f]{64}$/.test(c.h || ''))) return json({ error: 'invalid codes' }, 400);
      n.updated = new Date().toISOString();
      await env.GATE.put('gate', JSON.stringify(n));
      MEM.gate = n; MEM.at = Date.now(); MEM.dev.clear();
      return json({ ok: true, updated: n.updated });
    }
    if (p === '/api/admin/devices/reset' && req.method === 'POST') {
      let b = {}; try { b = await req.json(); } catch (e) {}
      if (!/^[0-9a-f]{64}$/.test(b.h || '')) return json({ error: 'invalid code hash' }, 400);
      const devs = (await env.GATE.get('c:' + b.h, 'json')) || [];
      for (const id of devs) await env.GATE.delete('d:' + id);
      await env.GATE.delete('c:' + b.h); MEM.dev.clear();
      return json({ ok: true, cleared: devs.length });
    }
    return json({ error: 'not found' }, 404);
  }

  /* ---- everything else: enforce the gate at the edge ---- */
  if (g) {
    const why = lockWhy(g), nav = req.method === 'GET' && (req.headers.get('sec-fetch-dest') === 'document' || (req.headers.get('accept') || '').includes('text/html'));
    if (why && p === '/sw.js' && why !== 'locked') return new Response(TOMB_SW, { headers: { 'content-type': 'text/javascript', 'cache-control': 'no-cache', 'service-worker-allowed': '/' } });
    if (why && p !== '/sw.js' && !EXEMPT.test(p)) {
      if (nav) return lockPage(env, req, why, 403);
      return new Response('Locked', { status: 403, headers: { 'cache-control': 'no-store' } });
    }
    if (!why && g.requireCode && nav && !EXEMPT.test(p) && !(await accessOk(env, g, req))) return lockPage(env, req, 'code', 401);
  }
  return env.ASSETS.fetch(req);
}
