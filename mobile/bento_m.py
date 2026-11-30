_old = '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>Compared</div><h2 class="big">Why schools move off the book.</h2>'+CMP+'</div>'
assert _old in HOME, 'cmp section not found'
def _wf(kind):
    S='stroke="rgba(255,255,255,.5)" stroke-width="1.5" fill="none"'
    D='stroke="rgba(255,255,255,.4)" stroke-width="1.5" fill="none" stroke-dasharray="3 3"'
    shapes={
     'list':'<rect x="1" y="1" width="62" height="14" rx="3" '+S+'/><rect x="1" y="20" width="62" height="14" rx="3" '+S+'/><rect x="1" y="39" width="62" height="14" rx="3" '+D+'/>',
     'grid':'<rect x="1" y="1" width="18" height="18" rx="3" '+S+'/><rect x="23" y="1" width="18" height="18" rx="3" '+D+'/><rect x="45" y="1" width="18" height="18" rx="3" '+S+'/><rect x="1" y="23" width="18" height="18" rx="3" '+D+'/><rect x="23" y="23" width="18" height="18" rx="3" '+S+'/><rect x="45" y="23" width="18" height="18" rx="3" '+D+'/>',
     'swap':'<rect x="1" y="1" width="62" height="24" rx="4" '+D+'/><rect x="38" y="6" width="14" height="14" rx="2" '+S+'/><rect x="1" y="30" width="62" height="24" rx="4" '+S+'/><rect x="8" y="35" width="14" height="14" rx="2" '+S+'/>',
     'stack':'<rect x="1" y="1" width="62" height="14" rx="3" '+S+'/><rect x="1" y="19" width="16" height="16" rx="3" '+S+'/><rect x="1" y="39" width="16" height="16" rx="3" '+S+'/><rect x="21" y="19" width="42" height="36" rx="3" '+D+'/>',
     'count':'<rect x="1" y="1" width="62" height="54" rx="4" '+D+'/><rect x="10" y="12" width="20" height="32" rx="3" '+S+'/><rect x="34" y="22" width="20" height="22" rx="3" '+S+'/>',
    }
    return '<svg class="pw" width="64" height="56" viewBox="0 0 64 56" aria-hidden="true">'+shapes[kind]+'</svg>'
def _meta(pill, txt):
    return '<div class="pm"><span class="pp2">'+pill+'</span><span>'+txt+'</span></div>'
BENTO = ('<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>Compared</div><h2 class="big">Why schools move off the book.</h2></div>'
 '<div class="pg">'
 '<div class="pt ph s2" style="height:230px"><img src="@@HERO@@" alt="A teacher with her class"><div class="pshade"></div>' + _meta('Teachers', 'Register done before the bell') + '</div>'
 '<div class="pt lg s2"><img src="@@LOGOW@@" alt="Termy" class="plogo"><span class="pmini">One register for the whole school</span></div>'
 '<div class="pt"><p class="pq">A class of 40 marked in two minutes.</p>' + _wf('list') + _meta('Register', '') + '</div>'
 '<div class="pt"><p class="pq">Every unmarked class, at a glance.</p>' + _wf('grid') + _meta('Head', '') + '</div>'
 '<div class="pt ph s2" style="height:300px"><img src="@@GIRL@@" alt="A pupil in class"><div class="pshade"></div><div class="pm" style="justify-content:space-between;width:100%"><span class="pp2">Demo</span><a class="pbtn" href="#contact">Watch demo <span>&rarr;</span></a></div></div>'
 '<div class="pt s2"><p class="pq lgq">A lost page is a lost term. Termy saves every register.</p>' + _wf('stack') + _meta('Records', 'Saved, synced, backed up') + '</div>'
 '<div class="pt"><p class="pq">Fix a wrong mark the same day.</p>' + _wf('swap') + _meta('Teachers', '') + '</div>'
 '<div class="pt"><p class="pq">Absent pupils counted for you.</p>' + _wf('count') + _meta('Admin', '') + '</div>'
 '</div>')
HOME = HOME.replace(_old, BENTO, 1)
CSS += r"""
/* ===== dark bento (piplanning style, Jojo 16/11) ===== */
.pg{display:grid;grid-template-columns:1fr 1fr;gap:3px;margin:24px calc(-1 * max(16px,env(safe-area-inset-left,0px)) + 8px) 0;padding:0}
.pt{position:relative;overflow:hidden;border-radius:14px;background:#191d36;color:#eef1ff;padding:18px 16px 14px;min-height:250px;display:flex;flex-direction:column;gap:14px}
.pt.s2{grid-column:span 2;min-height:200px}
.pq{margin:0;font:400 19px/1.3 var(--body);letter-spacing:-.01em;color:#eef1ff}
.pq.lgq{font-size:23px;max-width:22ch}
.pw{margin:auto auto 0}
.pm{display:flex;align-items:center;gap:10px;margin-top:auto;font-size:12px;color:#9aa3c7;position:relative;z-index:2}
.pp2{font:600 11px var(--body);padding:4px 8px;border-radius:6px;background:rgba(255,255,255,.14);color:#fff}
.pt.ph{padding:0;justify-content:flex-end}
.pt.ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.pshade{position:absolute;inset:0;background:linear-gradient(0deg,rgba(25,29,54,.92) 0%,rgba(25,29,54,.25) 45%,rgba(25,29,54,0) 70%)}
.pt.ph .pm{margin:0;padding:14px 16px}
.pbtn{display:inline-flex;align-items:center;gap:14px;height:38px;padding:0 14px;border-radius:8px;background:#fff;color:#0d1330;font:500 15px var(--body);text-decoration:none}
.pbtn span{font-size:13px}
.pt.lg{min-height:150px;justify-content:space-between}
.plogo{height:44px;width:auto;align-self:flex-start;filter:brightness(0) invert(1)}
.pmini{font-size:13px;color:#9aa3c7}
.pt:active{transform:scale(.99)}
"""
CSS += r"""
/* ===== pricing plans as bento: School + Network side by side (Jojo 16/11) ===== */
#v-pricing .grid{grid-template-columns:1fr 1fr;gap:10px}
#v-pricing .grid>.plan:nth-child(1),#v-pricing .grid>.plan:nth-child(4){grid-column:span 2}
#v-pricing .grid>.plan:nth-child(2),#v-pricing .grid>.plan:nth-child(3){padding:18px 14px;gap:14px}
#v-pricing .grid>.plan:nth-child(2) .price,#v-pricing .grid>.plan:nth-child(3) .price{font-size:34px}
#v-pricing .grid>.plan:nth-child(2) ul,#v-pricing .grid>.plan:nth-child(3) ul{font-size:13px;gap:8px;line-height:18px}
#v-pricing .grid>.plan:nth-child(2) li::before,#v-pricing .grid>.plan:nth-child(3) li::before{content:"\2713\00a0"}
#v-pricing .grid>.plan:nth-child(2) .btn,#v-pricing .grid>.plan:nth-child(3) .btn{height:44px;padding:0 10px;font-size:14px;margin-top:auto;width:100%}
#v-pricing .grid>.plan:nth-child(2)>div:first-child{flex-direction:column;align-items:flex-start!important;gap:8px}
#v-pricing .grid>.plan:nth-child(2) .chip{font-size:11px;padding:4px 8px}
#v-pricing .grid>.plan:nth-child(3){background:#0d1330}
#v-pricing .grid>.plan:nth-child(3) .btn{background:#fff;color:#0d1330}
"""
# ===== 3D icons from Jojo (16/11) replace the glossy squircle icons =====
exec(open('icons3d/uris.py').read())
def _g3(label, key, y):
    return '<div class="gw" style="--y:%dpx"><img class="g3" src="%s" alt="" width="64" height="64"><span>%s</span></div>' % (y, URIS[key], label)
_NEWICONS = ('<div class="icons">' + _g3('Attendance', 'check', 34) + _g3('Absent today', 'diamond', 12) + _g3('Import', 'download', 0) + _g3('History', 'history', 12) + _g3('Class lists', 'folder', 34) + '</div>')
assert ICONS in HOME
HOME = HOME.replace(ICONS, _NEWICONS, 1)
CSS += ".g3{width:min(64px,16vw);height:auto;aspect-ratio:1;object-fit:contain;filter:drop-shadow(0 10px 14px rgba(13,19,48,.12))}"
