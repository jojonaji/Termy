CSS += r"""
/* ===== floating glass menu (Jojo 16/11) ===== */
.menu{position:fixed;inset:0;z-index:40;background:rgba(9,13,34,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);color:#fff;padding:max(10px,env(safe-area-inset-top,0px)) max(10px,env(safe-area-inset-right,0px)) 16px max(10px,env(safe-area-inset-left,0px));display:block}
.menu[hidden]{display:none}
.mwrap{display:flex;flex-direction:column;gap:10px;max-width:520px;margin:0 auto}
.mbar{display:flex;align-items:center;justify-content:space-between;width:100%;height:58px;padding:0 22px 0 9px;border-radius:22px;border:1px solid rgba(255,255,255,.12);background:rgba(20,26,56,.82);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);color:#fff;font:500 20px var(--sg);letter-spacing:-.01em;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.25);animation:mdrop .5s var(--ease) both}
.mbar .xc{width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.06);display:flex;align-items:center;justify-content:center;transition:background .3s var(--ease),transform .4s var(--ease)}
.mbar:active .xc{background:var(--gold);color:var(--ink);transform:rotate(90deg)}
.mcard{border-radius:28px;border:1px solid rgba(255,255,255,.12);background:rgba(20,26,56,.86);-webkit-backdrop-filter:blur(22px) saturate(140%);backdrop-filter:blur(22px) saturate(140%);padding:14px 30px 26px;box-shadow:0 24px 60px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.08);animation:mdrop .6s .05s var(--ease) both}
.menu .mcard nav{display:flex;flex-direction:column;margin:0;flex:none}
.menu .mcard nav a{font:500 30px/1.1 var(--sg);letter-spacing:-.02em;color:#fff;text-decoration:none;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.08);display:block;transition:color .3s var(--ease),padding-left .4s var(--ease);animation:mitem .6s var(--ease) both}
.menu .mcard nav a:nth-child(1){animation-delay:.08s}.menu .mcard nav a:nth-child(2){animation-delay:.12s}.menu .mcard nav a:nth-child(3){animation-delay:.16s}.menu .mcard nav a:nth-child(4){animation-delay:.2s}
.menu .mcard nav a.on{color:var(--gold)}
.menu .mcard nav a:active{padding-left:10px;color:var(--gold)}
.msub{display:flex;flex-wrap:wrap;gap:6px 14px;padding-top:22px;animation:mitem .6s .26s var(--ease) both}
.msub a{font:400 15px var(--sg);color:rgba(255,255,255,.55);text-decoration:none}
.msub a:active,.msub a:hover{color:#fff}
@keyframes mdrop{from{opacity:0;transform:translateY(-14px) scale(.98)}to{opacity:1;transform:none}}
@keyframes mitem{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.mbar,.mcard,.menu .mcard nav a,.msub{animation:none}}
"""
CSS += r"""
/* ===== centred hero + centred logo beam (Jojo 16/11) ===== */
.hero2 .wrap.in{text-align:center}
.hero2 .pill2{border-radius:999px}
.hero2 .lead{margin-left:auto;margin-right:auto;max-width:34ch}
.hero2 .ctas{justify-content:center}
.belt{--cx:50%}
.lay.sk{clip-path:inset(0 50% 0 0)}
.lay.dt{clip-path:inset(0 0 0 50%)}
.beam{left:50%}
.core{left:50%}
"""
import sys as _s; _s.path.insert(0,'shared')
import logos as _lg
CSS += _lg.CSS + ".slogos{padding:36px 0 28px}.slr{gap:44px;animation-duration:30s}"
_mk = "'<div class=\"wrap rv\"><div class=\"eyebrow\"><span>&#10022;</span>One school, one place</div>"
HOME = HOME.replace('<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>One school, one place</div>', _lg.strip() + '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>One school, one place</div>', 1)
