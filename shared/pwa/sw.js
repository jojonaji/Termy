/* Termy service worker: whole site works offline once visited.
   Pages: network first, fall back to the cached copy of that page, else to the cached app.
   Static files (icons, fonts, images): cache first. Bump VERSION on breaking changes. */
const VERSION = 'termy-v6';
const SHELL = ['/app', '/m', '/', '/app/manifest.webmanifest', '/locked.html', '/apple-touch-icon.png', '/app/icon-192.png', '/app/icon-512.png', '/assets/mark.png'];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => Promise.all(SHELL.map((u) => fetch(u).then(clean).then((r) => { if (r.ok) return c.put(u === '/' ? self.location.origin + '/' : self.location.origin + u, r); }).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
// Cloudflare redirects /app -> /app/ and Vercel /app/ -> /app: store a clean (non-redirected) copy so offline navigations never fail
function clean(res) { return res.redirected ? res.blob().then((b) => new Response(b, { status: res.status, statusText: res.statusText, headers: res.headers })) : Promise.resolve(res); }
function pageKey(url) { const u = new URL(url); return u.origin + (u.pathname.replace(/\/$/, '') || '/'); }
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.pathname === '/gate.json' || /^\/(hq|api)(\/|$)/.test(url.pathname)) return; // always live: access gate and staff console
  if (req.mode === 'navigate') {
    const key = pageKey(req.url);
    e.respondWith(fetch(req).then((res) => { if (res.ok) { clean(res.clone()).then((copy) => caches.open(VERSION).then((c) => c.put(key, copy))); } return res; })
      .catch(() => caches.match(key).then((hit) => hit || caches.match(url.origin + '/app'))));
    return;
  }
  const cacheable = url.origin === location.origin || /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (!cacheable) return;
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((res) => {
    if (res.ok || res.type === 'opaque') { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
    return res;
  })));
});
