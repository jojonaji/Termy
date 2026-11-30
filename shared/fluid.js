/* Termy fluid buttons: a gooey blob follows the pointer inside main buttons (Jojo 30/11, "gooey follow").
   Works by event delegation, so buttons re-rendered by the app runtime keep the effect.
   Main buttons only: dark, blue and gold primaries plus the round demo button. Outline buttons are left alone. */
(function () {
  if (window.__termyFluid) return; window.__termyFluid = 1;
  var reduce = false;
  try { reduce = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  if (reduce) return;
  var SEL = 'a.btn-blue,.gbtn,.demo-fab,.btn:not(.gh):not(.l):not([disabled])';
  var css = document.createElement('style');
  css.textContent =
    '.fl-on{position:relative;overflow:hidden;isolation:isolate}' +
    '.fl-goo{position:absolute;inset:-12px;pointer-events:none;z-index:-1;filter:url(#fl-goo)}' +
    '.fl-goo i{position:absolute;left:0;top:0;border-radius:50%;background:var(--fl,#3d5afe);will-change:transform;transform:translate(-999px,-999px) scale(0)}' +
    '.fl-goo i:nth-child(1){width:54px;height:54px;margin:-27px 0 0 -27px}' +
    '.fl-goo i:nth-child(2){width:40px;height:40px;margin:-20px 0 0 -20px}' +
    '.fl-goo i:nth-child(3){width:32px;height:32px;margin:-16px 0 0 -16px}';
  document.head.appendChild(css);
  var svg = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="fl-goo"><feGaussianBlur in="SourceGraphic" stdDeviation="7" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -10"/></filter></svg>';
  function addSvg() { if (!document.getElementById('fl-goo')) { var d = document.createElement('div'); d.innerHTML = svg; document.body.appendChild(d.firstChild); } }
  if (document.body) addSvg(); else document.addEventListener('DOMContentLoaded', addSvg);

  function tint(el) {
    var c = getComputedStyle(el), m = (c.backgroundColor || '').match(/\d+/g), bi = c.backgroundImage || '';
    if (bi.indexOf('gradient') > -1 && /(39, 70, 251|101, 133, 255|91, 120, 255|74, 104, 255)/.test(bi)) return '#1a2cc4';
    if (!m) return '#3d5afe';
    var r = +m[0], g = +m[1], b = +m[2], a = m[3] === undefined ? 1 : +m[3];
    if (a === 0) return '#1a2cc4';
    if (r > 200 && g > 150 && b < 110) return '#fff1bf';          // gold
    if (b > 200 && r < 120) return '#1a2cc4';                      // blue
    if (r + g + b < 160) return '#3d5afe';                         // dark ink / navy
    return '#e8eeff';
  }
  var cur = null, raf = 0, T = { x: 0, y: 0 }, P = [], S = 0, ST = 0;
  function setup(el) {
    if (!el.__fl) {
      el.classList.add('fl-on');
      var g = document.createElement('span'); g.className = 'fl-goo'; g.setAttribute('aria-hidden', 'true');
      g.innerHTML = '<i></i><i></i><i></i>'; el.insertBefore(g, el.firstChild);
      el.__fl = g;
    }
    el.__fl.style.setProperty('--fl', tint(el));
    return el.__fl;
  }
  function loop() {
    raf = 0; if (!cur) return;
    var k = [0.42, 0.3, 0.24];
    S += (ST - S) * 0.18;
    for (var i = 0; i < 3; i++) {
      var p = P[i], src = i ? P[i - 1] : T;
      p.x += (src.x - p.x) * k[i]; p.y += (src.y - p.y) * k[i];
      var dx = src.x - p.x, dy = src.y - p.y, sp = Math.min(Math.hypot(dx, dy) / 40, 0.5);
      var ang = Math.atan2(dy, dx) * 57.3;
      cur.__fl.children[i].style.transform = 'translate(' + p.x + 'px,' + p.y + 'px) rotate(' + ang + 'deg) scale(' + (S * (1 + sp)) + ',' + (S * (1 - sp * 0.5)) + ')';
    }
    if (ST > 0 || S > 0.02) raf = requestAnimationFrame(loop);
    else { for (var j = 0; j < 3; j++) cur.__fl.children[j].style.transform = 'translate(-999px,-999px) scale(0)'; cur = null; }
  }
  function pos(e, el) { var r = el.getBoundingClientRect(); return { x: e.clientX - r.left + 12, y: e.clientY - r.top + 12 }; }
  function enter(e, el) {
    setup(el); cur = el; var q = pos(e, el); T.x = q.x; T.y = q.y;
    P = [{ x: q.x, y: q.y }, { x: q.x, y: q.y }, { x: q.x, y: q.y }]; S = 0; ST = 1;
    if (!raf) raf = requestAnimationFrame(loop);
  }
  document.addEventListener('pointerover', function (e) {
    var el = e.target.closest && e.target.closest(SEL); if (!el || el === cur) return; enter(e, el);
  }, { passive: true });
  document.addEventListener('pointermove', function (e) {
    if (!cur) return; var q = pos(e, cur); T.x = q.x; T.y = q.y;
    if (!cur.contains(e.target)) ST = 0;
    if (!raf) raf = requestAnimationFrame(loop);
  }, { passive: true });
  document.addEventListener('pointerout', function (e) {
    if (cur && (!e.relatedTarget || !cur.contains(e.relatedTarget))) { ST = 0; if (!raf) raf = requestAnimationFrame(loop); }
  }, { passive: true });
  document.addEventListener('pointerdown', function (e) {
    var el = e.target.closest && e.target.closest(SEL); if (!el) return;
    if (el !== cur) enter(e, el); ST = 1.35; setTimeout(function () { if (cur === el) ST = e.pointerType === 'mouse' ? 1 : 0; if (!raf) raf = requestAnimationFrame(loop); }, 260);
  }, { passive: true });
})();
