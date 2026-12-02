/* Termy app service worker: makes /app installable and usable offline.
   Pages: network first, falling back to the cached copy (so a dropped connection at 8am still opens the register).
   Static files (icons, fonts, images): cache first. Bump VERSION on breaking changes. */
const VERSION = 'termy-app-v1';
const SHELL = ['/app', '/app/manifest.webmanifest', '/app/icon-192.png', '/app/icon-512.png', '/assets/mark.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const isPage = req.mode === 'navigate' || (url.origin === location.origin && url.pathname.startsWith('/app') && !/\.\w+$/.test(url.pathname));
  if (isPage) {
    e.respondWith(fetch(req).then((res) => { const copy = res.clone(); caches.open(VERSION).then((c) => c.put('/app', copy)); return res; })
      .catch(() => caches.match('/app')));
    return;
  }
  const cacheable = url.origin === location.origin || /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (!cacheable) return;
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((res) => {
    if (res.ok || res.type === 'opaque') { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
    return res;
  })));
});
