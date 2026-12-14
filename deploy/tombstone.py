"""Replace the built site with a tombstone: every URL shows "This copy has been removed", and installed copies
clean themselves up (a self-destructing service worker). Use it when the prototype phase is over.

    python3 -I deploy/build_site.py && python3 -I deploy/tombstone.py --yes     (then commit and push deploy to go live)

Only touches deploy/site. To bring the demo back, run build_site.py again (and push).
Does not need any token. See .claude/skills/termy-build-deploy."""
import os, shutil, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
OUT = ROOT + 'deploy/site/'
if '--yes' not in sys.argv:
    sys.exit('This deletes the built site in deploy/site and leaves only a "removed" page. Re-run with --yes.')
page = open(ROOT + 'shared/locked.html').read().replace("q.get('why')||'locked'", "q.get('why')||'wiped'")
assert "||'wiped'" in page
for n in os.listdir(OUT):
    p = OUT + n
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for n in ('index.html', '404.html'): open(OUT + n, 'w').write(page)
open(OUT + 'gate.json', 'w').write(json.dumps({'v': 1, 'state': 'wiped', 'lockAt': None, 'requireCode': False, 'salt': '', 'codes': [], 'message': '', 'updated': None}))
open(OUT + 'sw.js', 'w').write("""// Termy tombstone: removes every cache and unregisters itself on every device that still has the app.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) await caches.delete(k);
  await self.registration.unregister();
  for (const c of await self.clients.matchAll({ type: 'window' })) c.navigate(c.url);
})()));
""")
open(OUT + 'robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
open(OUT + '_headers', 'w').write('/sw.js\n  Cache-Control: no-cache\n  Service-Worker-Allowed: /\n/gate.json\n  Cache-Control: no-store\n')
print('tombstone written:', sorted(os.listdir(OUT)))
