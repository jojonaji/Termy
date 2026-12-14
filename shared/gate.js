/* Termy access gate: inlined in the <head> of every public page by deploy/build_site.py.
   Reads /gate.json (written by Termy HQ) and locks this copy of the demo when told to:
   - state "locked"  : lock screen, nothing is deleted (reversible)
   - state "wiped"   : lock screen, and the lock page clears caches, service worker and saved data on this device
   - lockAt <time>   : same as wiped once that moment passes (the link stops working for everyone)
   - requireCode     : a valid, un-revoked invite code must be entered first (with the Worker, the server tracks devices per code)
   Offline: the last gate.json seen is kept, and lockAt is still enforced from the device clock.
   If it has never been online with a gate.json, it stays open. No tokens, no secrets here. */
(function () {
  var P = location.pathname;
  if (/^\/(locked|hq)(\.html|\/|$)/.test(P)) return;
  var GK = 'termy.gate', PK = 'termy.pass';
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function now() { return Date.now(); }
  function sha(s) {
    if (!(window.crypto && crypto.subtle && window.TextEncoder)) return Promise.reject(new Error('nocrypto'));
    return crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)).then(function (b) {
      return Array.prototype.map.call(new Uint8Array(b), function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
    });
  }
  var gone = false;
  function stop(why) {
    if (gone) return; gone = true;
    // the lock page clears caches, the service worker and saved data for "wiped" and "expired" (so it still opens offline)
    var from = location.pathname + location.search + location.hash;
    location.replace('/locked.html?why=' + encodeURIComponent(why) + '&from=' + encodeURIComponent(from));
  }
  function verdict(g, cb) {
    if (!g) return cb(null);
    if (g.state === 'wiped') return cb('wiped');
    if (g.state === 'locked') return cb('locked');
    if (g.lockAt && now() >= Date.parse(g.lockAt)) return cb('expired');
    if (!g.requireCode) return cb(null);
    if (g.server) { // Worker mode: the server knows which devices hold a valid code
      return fetch('/api/check', { cache: 'no-store', credentials: 'same-origin' }).then(function (r) { return r.json(); }).then(function (j) { cb(j.ok ? null : (j.why || 'code')); }, function () { cb(null); });
    }
    var c = get(PK); if (!c) return cb('code');
    sha((g.salt || '') + ':' + c).then(function (h) {
      var m = (g.codes || []).filter(function (x) { return x.h === h; })[0];
      cb(!m || m.revoked || (m.exp && now() >= Date.parse(m.exp)) ? 'code-revoked' : null);
    }, function () { cb('code'); });
  }
  var cached = null; try { cached = JSON.parse(get(GK) || 'null'); } catch (e) {}
  // instant check from the last gate.json this device saw, before anything renders
  if (cached) {
    if (cached.state === 'wiped' || cached.state === 'locked') return stop(cached.state);
    if (cached.lockAt && now() >= Date.parse(cached.lockAt)) return stop('expired');
    if (cached.requireCode && !cached.server && !get(PK)) return stop('code');
  }
  function check() {
    fetch('/gate.json?t=' + now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (g) {
      if (!g || g.v !== 1) return;
      set(GK, JSON.stringify(g)); cached = g;
      verdict(g, function (w) { if (w) stop(w); });
    }).catch(function () {
      var g = null; try { g = JSON.parse(get(GK) || 'null'); } catch (e) {}
      verdict(g, function (w) { if (w) stop(w); });
    });
  }
  check();
  setInterval(check, 60000);
  addEventListener('online', check);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) check(); });
})();
