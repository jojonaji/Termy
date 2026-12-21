import os, re
from shad import SHAD
from pure import PURE, sentence_labels
from soft import SOFT
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)
LOGO = '/_blob/8c0ef6cd7510e58ba7dd5558fb55de16'

# One date for the whole product demo. 17/11/2026 is a real Tuesday.
TODAY = '17/11/2026'
DATE = 'TUESDAY 17/11/2026 · FIRST TERM, WEEK 9'
EASE = 'cubic-bezier(.16,1,.3,1)'

CSS = r"""
*{box-sizing:border-box}
body{margin:0;font-family:'Instrument Sans',system-ui,sans-serif;color:#0d1330}
button,input,select,textarea{font-family:inherit;border-radius:0;color:#0d1330}
button{cursor:pointer}
a{color:#2746fb}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #0d1330;outline-offset:2px;box-shadow:0 0 0 2px #efbc2c;position:relative;z-index:3}
.app{width:1366px;height:768px;display:flex;flex-direction:column;overflow:hidden;background:#f3f6fd;position:relative}
.top{height:60px;flex:none;background:#fcfdff;border-bottom:2px solid #d9e0f2;display:flex;align-items:center;justify-content:space-between;padding:0 20px 0 18px;position:relative;z-index:5}
.sch{font-family:'Space Grotesk',sans-serif;font-size:17px;font-weight:700;letter-spacing:-.01em}
.chip{font-size:11px;font-weight:700;letter-spacing:.08em;padding:0 10px;height:28px;display:inline-flex;align-items:center;gap:7px;background:#e9edff;color:#2746fb;white-space:nowrap}
.chip.gold{background:#efbc2c;color:#0d1330}
.chip.line{background:#fcfdff;color:#0d1330;box-shadow:inset 0 0 0 2px #d9e0f2}
.chip .dot{width:7px;height:7px;background:#0a7a4b;flex:none}
a.tl,.tl{font-size:13px;font-weight:600;color:#2746fb;text-decoration:none}a.tl:hover{text-decoration:underline}
.av{width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;color:#fff;background:#0d1330;text-decoration:none;flex:none;font-family:'Space Grotesk',sans-serif;transition:background .5s cubic-bezier(.16,1,.3,1),color .5s}
.av.b{background:#2746fb}
.av.t{background:#e9edff;color:#2746fb}
a.av:hover{background:#efbc2c;color:#0d1330}
.bell{position:relative;width:36px;height:36px;display:flex;align-items:center;justify-content:center;color:#0d1330;text-decoration:none;border:2px solid #d9e0f2;background:#fcfdff;transition:background .5s cubic-bezier(.16,1,.3,1),border-color .5s}
.bell:hover{background:#efbc2c;border-color:#efbc2c}
.bell i{position:absolute;top:-6px;right:-6px;min-width:16px;height:16px;padding:0 4px;background:#b3261e;color:#fff;font-size:10px;font-weight:700;font-style:normal;display:flex;align-items:center;justify-content:center}
.who{display:flex;flex-direction:column;align-items:flex-end;line-height:15px}
.who b{font-family:'Space Grotesk',sans-serif;font-size:13px;font-weight:600}
.who span{font-size:11px;color:#5b6670}
/* icon squircles: the only round thing in the shell */
.sq{width:28px;height:28px;border-radius:9px;display:flex;align-items:center;justify-content:center;flex:none;color:#fff;background:linear-gradient(180deg,#5d78ff,#2746fb);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),inset 0 -2px 3px rgba(13,19,48,.22),0 2px 5px rgba(39,70,251,.22);transition:background .5s cubic-bezier(.16,1,.3,1),color .5s,box-shadow .5s}
.sq.t{background:linear-gradient(180deg,#f2f5ff,#e2e8ff);color:#2746fb;box-shadow:inset 0 1px 0 #fff,inset 0 -1px 2px rgba(39,70,251,.12)}
.sq.w{background:linear-gradient(180deg,#fff,#eef2ff);color:#2746fb;box-shadow:inset 0 1px 0 #fff,inset 0 -2px 3px rgba(13,19,48,.12),0 2px 5px rgba(13,19,48,.2)}
.sq.gd{background:linear-gradient(180deg,#f8d15c,#efbc2c);color:#0d1330;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),inset 0 -2px 3px rgba(120,80,0,.25),0 2px 5px rgba(239,188,44,.3)}
.sq.n{background:linear-gradient(180deg,#27305c,#0d1330);box-shadow:inset 0 1px 0 rgba(255,255,255,.3),inset 0 -2px 3px rgba(0,0,0,.4),0 2px 5px rgba(13,19,48,.25)}
.sq.gr{background:linear-gradient(180deg,#19a268,#0a7a4b);box-shadow:inset 0 1px 0 rgba(255,255,255,.45),inset 0 -2px 3px rgba(0,40,20,.3),0 2px 5px rgba(10,122,75,.25)}
.sq.rd{background:linear-gradient(180deg,#d6453c,#b3261e);box-shadow:inset 0 1px 0 rgba(255,255,255,.4),inset 0 -2px 3px rgba(60,0,0,.3),0 2px 5px rgba(179,38,30,.25)}
.sq.lg{width:40px;height:40px;border-radius:12px}
.sq.xl{width:56px;height:56px;border-radius:17px}
.side{width:216px;flex:none;background:#fcfdff;border-right:2px solid #d9e0f2;padding:12px 10px 10px;display:flex;flex-direction:column;gap:2px;overflow:hidden}
.ng{font-size:10px;font-weight:700;letter-spacing:.12em;color:#5b6670;padding:10px 10px 4px}
a.nv{display:flex;align-items:center;gap:10px;height:38px;padding:0 8px 0 6px;color:#0d1330;font-size:14px;font-weight:500;text-decoration:none;position:relative;transition:background .5s cubic-bezier(.16,1,.3,1),color .5s}
a.nv:hover{background:#efbc2c}
a.nv:hover .sq{background:linear-gradient(180deg,#27305c,#0d1330);color:#fff}
a.nv.on{background:#2746fb;color:#fff;font-weight:600}
a.nv.on .sq{background:linear-gradient(180deg,#fff,#eef2ff);color:#2746fb;box-shadow:inset 0 1px 0 #fff,inset 0 -2px 3px rgba(13,19,48,.14),0 2px 5px rgba(13,19,48,.25)}
a.nv.on:hover{background:#0d1330}
a.nv .ct{margin-left:auto;font-size:11px;font-weight:700;min-width:20px;height:20px;padding:0 6px;display:flex;align-items:center;justify-content:center;background:#b3261e;color:#fff}
a.nv .ct.q{background:#e9edff;color:#2746fb}
a.nv.on .ct.q{background:rgba(255,255,255,.2);color:#fff}
.sp{flex:1}
.mini{background:#0d1330;color:#fff;padding:12px 14px;font-size:13px;line-height:18px;position:relative;overflow:hidden}
.mini::before{content:"";position:absolute;right:-40px;top:-40px;width:120px;height:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(39,70,251,.75),rgba(39,70,251,0))}
.mini>*{position:relative}
.mini b{display:block;font-family:'DM Sans',sans-serif;font-size:15px;letter-spacing:-.02em;margin-bottom:3px}
.main{flex:1;min-width:0;min-height:0;padding:18px 28px 18px;display:flex;flex-direction:column;gap:14px;position:relative}
.hd{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;flex:none;min-height:60px}
.eb{font-size:11px;font-weight:700;letter-spacing:.1em;color:#2746fb;display:flex;align-items:center;gap:8px}
.eb a{color:#5b6670;text-decoration:none}.eb a:hover{color:#2746fb;text-decoration:underline}
.eb i{font-style:normal;color:#aab3c8}
h1.t{margin:4px 0 0;font-family:'DM Sans',sans-serif;font-weight:800;font-size:36px;line-height:38px;letter-spacing:-.045em;white-space:nowrap}
h2.s{margin:0;font-family:'DM Sans',sans-serif;font-weight:800;font-size:19px;line-height:24px;letter-spacing:-.035em}
.acts{display:flex;gap:8px;align-items:center}
.btn{height:40px;padding:0 18px;border:0;font-weight:600;font-size:14px;background:linear-gradient(180deg,#4a66ff,#2746fb);color:#fff;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;gap:8px;white-space:nowrap;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 6px 14px -8px rgba(39,70,251,.8);transition:background .5s cubic-bezier(.16,1,.3,1),color .5s,transform .3s cubic-bezier(.16,1,.3,1),box-shadow .5s}
.btn:hover{background:#0d1330;box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}
.btn:active{transform:translateY(1px)}
.btn.bk{background:#0d1330;box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}.btn.bk:hover{background:#efbc2c;color:#0d1330}
.btn.gh{background:#fcfdff;color:#0d1330;box-shadow:inset 0 0 0 2px #0d1330}.btn.gh:hover{background:#efbc2c}
.btn.gh.w{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.8)}.btn.gh.w:hover{background:#fcfdff;color:#0d1330;box-shadow:inset 0 0 0 2px #fcfdff}
.btn.gh.dng{color:#b3261e;box-shadow:inset 0 0 0 2px #b3261e}.btn.gh.dng:hover{background:#b3261e;color:#fff}
.btn.y{background:#efbc2c;color:#0d1330;box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}.btn.y:hover{background:#0d1330;color:#fff}
.btn.gn{background:#0a7a4b;box-shadow:inset 0 1px 0 rgba(255,255,255,.3)}
.btn.sm{height:32px;padding:0 12px;font-size:13px}
.btn.lg{height:52px;padding:0 28px;font-size:16px}
.btn[disabled]{background:#e6ebf7;color:#5b6670;cursor:not-allowed;box-shadow:none;transform:none}
.g{display:grid;gap:2px;background:#d9e0f2;border:2px solid #d9e0f2}
.c{background:#fcfdff;padding:14px 16px;min-width:0;transition:background .6s cubic-bezier(.16,1,.3,1),color .6s;text-decoration:none;color:#0d1330;display:block;position:relative}
a.c:hover,.c.hv:hover{background:#efbc2c}
.c.bl{background:#2746fb;color:#fff}
a.c.bl:hover,.c.bl.hv:hover{background:#fcfdff;color:#0d1330}
.c.nv2{background:#0d1330;color:#fff}
a.c.nv2:hover{background:#efbc2c;color:#0d1330}
.c.gr{background:#f3f6fd}
.lb{font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670}
.c.bl .lb,.c.nv2 .lb{color:rgba(255,255,255,.8)}
a.c.bl:hover .lb{color:#5b6670}
a.c.nv2:hover .lb,a.c:hover .lb{color:#0d1330}
a.c.bl:hover .lb{color:#5b6670}
.big{font-family:'DM Sans',sans-serif;font-weight:800;font-size:34px;line-height:36px;letter-spacing:-.045em}
.big.x{font-size:46px;line-height:48px}
.big small{font-family:'Instrument Sans',sans-serif;font-size:13px;font-weight:500;letter-spacing:0;color:#5b6670;margin-left:6px}
.sub{font-size:13px;line-height:18px;color:#5b6670}
.c.bl .sub,.c.nv2 .sub,.c.bl .big small,.c.nv2 .big small{color:rgba(255,255,255,.82)}
a.c.bl:hover .sub,a.c.bl:hover .big small{color:#5b6670}a.c.nv2:hover .sub,a.c:hover .sub,a.c.nv2:hover .big small,a.c:hover .big small{color:#0d1330}
a.c.bl:hover .sub{color:#5b6670}
/* KPI card: one shape everywhere */
.k{display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-height:92px}
.k .kt{display:flex;align-items:center;justify-content:space-between;gap:8px}
.k .kv{display:flex;align-items:baseline;gap:8px;white-space:nowrap}
.k .go{font-size:12px;font-weight:700;opacity:0;transform:translateX(-6px);transition:opacity .5s cubic-bezier(.16,1,.3,1),transform .5s cubic-bezier(.16,1,.3,1)}
a.k:hover .go{opacity:1;transform:none}
.up{color:#0a7a4b;font-weight:700}.dn{color:#b3261e;font-weight:700}
.c.bl .up,.c.nv2 .up,.c.bl .dn,.c.nv2 .dn{color:#fff}
.card{background:#fcfdff;border:2px solid #d9e0f2;min-width:0}
.ch{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 16px;height:44px;border-bottom:2px solid #d9e0f2;flex:none}
.scr{overflow-y:auto;min-height:0;scrollbar-width:thin;scrollbar-color:#b9c3dd transparent}
.scr::-webkit-scrollbar{width:10px}.scr::-webkit-scrollbar-thumb{background:#c9d2e8;border:3px solid #fcfdff}.scr::-webkit-scrollbar-track{background:transparent}
table{border-collapse:collapse;width:100%}
th{font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670;text-align:left;padding:0 14px;height:38px;background:#f3f6fd;border-bottom:2px solid #d9e0f2;position:sticky;top:0;z-index:1;white-space:nowrap}
td{padding:0 14px;height:46px;border-bottom:1px solid #e6ebf7;font-size:14px;white-space:nowrap}
th.n,td.n{text-align:right;font-variant-numeric:tabular-nums}
td.q{color:#5b6670;font-variant-numeric:tabular-nums}
tr.r{transition:background .5s cubic-bezier(.16,1,.3,1)}
tr.r:hover{background:#fff4cf}
td a{color:#2746fb;font-weight:600;text-decoration:none}td a:hover{text-decoration:underline}
.nm{font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:15px;letter-spacing:-.01em}
a.nm{color:#0d1330;text-decoration:none}a.nm:hover{color:#2746fb;text-decoration:underline}
.pp{display:flex;align-items:center;gap:10px}
.pp .av{width:30px;height:30px;font-size:11px}
.tag{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 9px;font-size:12px;font-weight:700;white-space:nowrap}
.t-g{background:#0a7a4b;color:#fff}.t-r{background:#b3261e;color:#fff}.t-y{background:#efbc2c;color:#0d1330}.t-b{background:#e9edff;color:#2746fb}.t-n{background:#e6ebf7;color:#0d1330}.t-k{background:#0d1330;color:#fff}
.t-gs{background:#e3f4ec;color:#075c39}.t-rs{background:#fbe9e7;color:#8f1d17}.t-ys{background:#fff4cf;color:#0d1330}
.bar{height:10px;background:#e6ebf7;position:relative;overflow:hidden}.bar i{position:absolute;left:0;top:0;bottom:0;background:#2746fb;transition:width .9s cubic-bezier(.16,1,.3,1)}
.bar.g1 i{background:#0a7a4b}.bar.r1 i{background:#b3261e}.bar.y1 i{background:#efbc2c}
.bar.th{height:6px}
.c.bl .bar{background:rgba(255,255,255,.25)}.c.bl .bar i{background:#efbc2c}
.in{height:40px;border:2px solid #d9e0f2;background:#fcfdff;padding:0 12px;font-size:14px;width:100%;transition:border-color .4s cubic-bezier(.16,1,.3,1),background .4s}
.in:hover{border-color:#0d1330}
.in:focus{border-color:#2746fb;background:#fff}
.in::placeholder{color:#7a8597}
textarea.in{height:auto;padding:10px 12px;resize:none;line-height:20px}
label.fl{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670;margin-bottom:6px}
.srch{position:relative;display:flex;align-items:center}
.srch svg{position:absolute;left:12px;color:#5b6670;pointer-events:none}
.srch .in{padding-left:38px}
.tabs{display:flex;gap:0}
.tab{height:36px;padding:0 14px;border:2px solid #d9e0f2;margin-right:-2px;background:#fcfdff;font-size:13px;font-weight:600;text-decoration:none;color:#0d1330;display:inline-flex;align-items:center;gap:8px;white-space:nowrap;transition:background .5s cubic-bezier(.16,1,.3,1),color .5s,border-color .5s}
.tab:hover{background:#efbc2c;border-color:#efbc2c;position:relative;z-index:1}.tab.on{background:#0d1330;color:#fff;border-color:#0d1330;position:relative;z-index:1}
.tab b{font-size:11px;padding:1px 6px;background:#e9edff;color:#2746fb}.tab.on b{background:rgba(255,255,255,.18);color:#fff}
.banner{flex:none;display:flex;align-items:center;gap:14px;padding:10px 16px;font-size:14px;line-height:20px;animation:rise .7s cubic-bezier(.16,1,.3,1) both}
.banner.ok{background:#0a7a4b;color:#fff}.banner.warn{background:#fff4cf;box-shadow:inset 0 0 0 2px #efbc2c}.banner.info{background:#e9edff;color:#0d1330}.banner.err{background:#fbe9e7;box-shadow:inset 0 0 0 2px #b3261e}
.banner .acts{margin-left:auto}
.toast{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);background:#0d1330;color:#fff;padding:12px 18px;font-size:14px;font-weight:600;z-index:20;display:flex;gap:12px;align-items:center;white-space:nowrap;box-shadow:0 18px 40px rgba(13,19,48,.3);animation:toast .7s cubic-bezier(.16,1,.3,1) both}
.toast i{width:8px;height:8px;background:#efbc2c;flex:none}
.scrim{position:absolute;inset:0;background:rgba(13,19,48,.55);z-index:30;display:flex;align-items:center;justify-content:center;animation:fade .5s cubic-bezier(.16,1,.3,1) both}
.dlg{width:460px;background:#fcfdff;padding:26px;border-top:6px solid #2746fb;box-shadow:0 30px 80px rgba(13,19,48,.4);animation:rise .7s cubic-bezier(.16,1,.3,1) both}
.sw{width:44px;height:24px;background:#c9d2e8;border:0;position:relative;padding:0;flex:none;transition:background .5s cubic-bezier(.16,1,.3,1)}
.sw::after{content:"";position:absolute;left:2px;top:2px;width:20px;height:20px;background:#fff;box-shadow:0 1px 3px rgba(13,19,48,.3);transition:transform .5s cubic-bezier(.16,1,.3,1)}
.sw.on{background:#2746fb}.sw.on::after{transform:translateX(20px)}
.empty{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:10px;padding:28px}
.empty h3{margin:6px 0 0;font-family:'DM Sans',sans-serif;font-weight:800;font-size:22px;letter-spacing:-.04em}
.empty p{margin:0;max-width:360px;font-size:14px;line-height:20px;color:#5b6670}
.sk{background:linear-gradient(90deg,#e6ebf7 0%,#f3f6fd 40%,#e6ebf7 80%);background-size:300% 100%;animation:sk 1.6s linear infinite;height:12px}
.steps{display:flex;gap:2px;background:#d9e0f2;border:2px solid #d9e0f2;flex:none}
.step{flex:1;background:#fcfdff;display:flex;align-items:center;gap:10px;height:44px;padding:0 14px;font-size:13px;font-weight:600;color:#5b6670}
.step i{font-style:normal;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;background:#e6ebf7;color:#0d1330;flex:none}
.step.done{color:#0d1330}.step.done i{background:#0a7a4b;color:#fff}
.step.on{background:#2746fb;color:#fff}.step.on i{background:#fff;color:#2746fb}
/* div tables: safe for sc-for (a real <table> would foster-parent the loop tag) */
.tb{min-width:0}
.tr{display:grid;grid-template-columns:var(--cols);align-items:center;min-height:46px;border-bottom:1px solid #e6ebf7;font-size:14px;transition:background .5s cubic-bezier(.16,1,.3,1)}
.tr>*{padding:0 14px;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tr.hdr{min-height:38px;background:#f3f6fd;border-bottom:2px solid #d9e0f2;position:sticky;top:0;z-index:2;font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670}
.tr:not(.hdr):hover{background:#fff4cf}
.tr .n{text-align:right;font-variant-numeric:tabular-nums}.tr .q{color:#5b6670;font-variant-numeric:tabular-nums}
.tr a{color:#2746fb;font-weight:600;text-decoration:none}.tr a:hover{text-decoration:underline}.tr a.nm{color:#0d1330}.tr a.nm:hover{color:#2746fb}
.tr .ov{overflow:visible}
/* charts */
.cht{position:relative;flex:1;min-height:0}
.cht .gl{position:absolute;left:34px;right:0;height:1px;background:#e6ebf7}
.cht .gl span{position:absolute;left:-34px;top:-7px;width:28px;text-align:right;font-size:11px;color:#5b6670;font-variant-numeric:tabular-nums}
.cht .pl{position:absolute;left:34px;right:0;top:0;bottom:0}
.cht svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.cht .pt{position:absolute;width:8px;height:8px;margin:-4px 0 0 -4px;background:#efbc2c;box-shadow:0 0 0 2px #fcfdff}
.cht .pt.last{background:#2746fb;width:10px;height:10px;margin:-5px 0 0 -5px}
.cht .vl{position:absolute;transform:translate(-100%,-150%);font-size:12px;font-weight:700;background:#0d1330;color:#fff;padding:2px 6px;white-space:nowrap}
.cht .pt.last{cursor:grab;touch-action:none;z-index:2;transition:left .14s cubic-bezier(.16,1,.3,1),top .14s cubic-bezier(.16,1,.3,1)}
.cht .pt.last::after{content:"";position:absolute;inset:-14px}
.cht .pt.last.dg{cursor:grabbing;transition:none}
.cht .pt.last:focus-visible{outline:3px solid #0d1330;outline-offset:3px}
.cht .vl{pointer-events:none;z-index:3;transition:left .14s cubic-bezier(.16,1,.3,1),top .14s cubic-bezier(.16,1,.3,1)}
.cht .vl.lf{transform:translate(-12%,-150%)}
@media (prefers-reduced-motion:reduce){.cht .pt.last,.cht .vl{transition:none}}
.xlb{display:flex;margin-left:34px;font-size:11px;color:#5b6670;justify-content:space-between;padding-top:6px;flex:none}
.bars{display:flex;gap:6px;align-items:flex-end}
.bars>div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:4px;height:100%;min-width:0}
.bars b{font-size:11px;font-weight:700;font-variant-numeric:tabular-nums}
.bars i{display:block;width:100%;background:#2746fb;transform-origin:bottom;animation:grow .9s cubic-bezier(.16,1,.3,1) both}
.bars span{font-size:11px;color:#5b6670;white-space:nowrap}
.lgd{display:flex;gap:14px;font-size:12px;color:#5b6670;align-items:center}
.lgd i{display:inline-block;width:10px;height:10px;margin-right:6px;vertical-align:-1px}
.rise>*{animation:rise .8s cubic-bezier(.16,1,.3,1) both}
.rise>*:nth-child(2){animation-delay:.04s}.rise>*:nth-child(3){animation-delay:.08s}.rise>*:nth-child(4){animation-delay:.12s}.rise>*:nth-child(5){animation-delay:.16s}.rise>*:nth-child(6){animation-delay:.2s}.rise>*:nth-child(7){animation-delay:.24s}.rise>*:nth-child(n+8){animation-delay:.28s}
@keyframes rise{from{opacity:.4;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:.3}to{opacity:1}}
@keyframes toast{from{opacity:.3;transform:translate(-50%,14px)}to{opacity:1;transform:translate(-50%,0)}}
@keyframes grow{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
@keyframes sk{from{background-position:100% 0}to{background-position:-200% 0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important}}
"""

I = {
 'home': '<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>',
 'check': '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/>',
 'tick': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'users': '<circle cx="9" cy="8" r="4"/><path d="M2 21v-1a6 6 0 0 1 12 0v1"/><path d="M16 4a4 4 0 0 1 0 8M22 21v-1a6 6 0 0 0-4-5.6"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a8 8 0 0 1 16 0v1"/>',
 'grade': '<path d="M4 4h16v16H4z"/><path d="M8 9h8M8 13h8M8 17h5"/>',
 'card': '<rect x="3" y="5" width="18" height="14"/><path d="M3 10h18M7 15h4"/>',
 'cal': '<rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'file': '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
 'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 1-1 1.7M12 17h.01"/>',
 'class': '<path d="M3 20V8l9-5 9 5v12"/><path d="M9 20v-6h6v6"/>',
 'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
 'import': '<path d="M12 3v12M7 10l5 5 5-5M4 19h16"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
 'alert': '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>',
 'out': '<path d="M9 4H5v16h4M16 8l4 4-4 4M20 12H9"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'print': '<path d="M7 8V3h10v5M7 17H4V9h16v8h-3"/><path d="M7 14h10v7H7z"/>',
 'wifi': '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0M12 20h.01"/>',
 'swap': '<path d="M4 8h14l-4-4M20 16H6l4 4"/>',
 'phone': '<rect x="7" y="2" width="10" height="20"/><path d="M11 18h2"/>',
 'msg': '<path d="M4 5h16v11H9l-5 4z"/>',
 'pen': '<path d="M4 20l4-1L20 7l-3-3L5 16z"/>',
 'up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
 'down': '<path d="M12 5v14M6 13l6 6 6-6"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'sheet': '<path d="M4 4h16v16H4z"/><path d="M4 10h16M4 15h16M10 4v16"/>',
}
# Lucide icons (MIT, lucide.dev), sleeker than the hand-drawn set (Jojo 04/12)
I.update({"alert": "<path d=\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3\" /><path d=\"M12 9v4\" /><path d=\"M12 17h.01\" />", "bell": "<path d=\"M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9\" /><path d=\"M10.3 21a1.94 1.94 0 0 0 3.4 0\" />", "cal": "<path d=\"M8 2v4\" /><path d=\"M16 2v4\" /><rect width=\"18\" height=\"18\" x=\"3\" y=\"4\" rx=\"2\" /><path d=\"M3 10h18\" />", "card": "<path d=\"M16 10h2\" /><path d=\"M16 14h2\" /><path d=\"M6.17 15a3 3 0 0 1 5.66 0\" /><circle cx=\"9\" cy=\"11\" r=\"2\" /><rect x=\"2\" y=\"5\" width=\"20\" height=\"14\" rx=\"2\" />", "chart": "<path d=\"M3 3v16a2 2 0 0 0 2 2h16\" /><path d=\"M18 17V9\" /><path d=\"M13 17V5\" /><path d=\"M8 17v-3\" />", "check": "<path d=\"M21 10.5V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h12.5\" /><path d=\"m9 11 3 3L22 4\" />", "class": "<path d=\"M14 22v-4a2 2 0 1 0-4 0v4\" /><path d=\"m18 10 3.447 1.724a1 1 0 0 1 .553.894V20a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-7.382a1 1 0 0 1 .553-.894L6 10\" /><path d=\"M18 5v17\" /><path d=\"m4 6 7.106-3.553a2 2 0 0 1 1.788 0L20 6\" /><path d=\"M6 5v17\" /><circle cx=\"12\" cy=\"9\" r=\"2\" />", "clock": "<circle cx=\"12\" cy=\"12\" r=\"10\" /><polyline points=\"12 6 12 12 16 14\" />", "down": "<path d=\"M12 5v14\" /><path d=\"m19 12-7 7-7-7\" />", "file": "<path d=\"M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z\" /><path d=\"M14 2v4a2 2 0 0 0 2 2h4\" /><path d=\"M10 9H8\" /><path d=\"M16 13H8\" /><path d=\"M16 17H8\" />", "gear": "<path d=\"M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z\" /><circle cx=\"12\" cy=\"12\" r=\"3\" />", "globe": "<circle cx=\"12\" cy=\"12\" r=\"10\" /><path d=\"M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20\" /><path d=\"M2 12h20\" />", "grade": "<path d=\"M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4\" /><path d=\"M2 6h4\" /><path d=\"M2 10h4\" /><path d=\"M2 14h4\" /><path d=\"M2 18h4\" /><path d=\"M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z\" />", "help": "<circle cx=\"12\" cy=\"12\" r=\"10\" /><path d=\"M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3\" /><path d=\"M12 17h.01\" />", "home": "<path d=\"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8\" /><path d=\"M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\" />", "import": "<path d=\"M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z\" /><path d=\"M14 2v4a2 2 0 0 0 2 2h4\" /><path d=\"M12 12v6\" /><path d=\"m15 15-3-3-3 3\" />", "msg": "<path d=\"M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z\" />", "out": "<path d=\"M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4\" /><polyline points=\"16 17 21 12 16 7\" /><line x1=\"21\" x2=\"9\" y1=\"12\" y2=\"12\" />", "pen": "<path d=\"M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z\" /><path d=\"m15 5 4 4\" />", "phone": "<rect width=\"14\" height=\"20\" x=\"5\" y=\"2\" rx=\"2\" ry=\"2\" /><path d=\"M12 18h.01\" />", "plus": "<path d=\"M5 12h14\" /><path d=\"M12 5v14\" />", "print": "<path d=\"M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2\" /><path d=\"M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6\" /><rect x=\"6\" y=\"14\" width=\"12\" height=\"8\" rx=\"1\" />", "search": "<circle cx=\"11\" cy=\"11\" r=\"8\" /><path d=\"m21 21-4.3-4.3\" />", "sheet": "<rect width=\"18\" height=\"18\" x=\"3\" y=\"3\" rx=\"2\" ry=\"2\" /><line x1=\"3\" x2=\"21\" y1=\"9\" y2=\"9\" /><line x1=\"3\" x2=\"21\" y1=\"15\" y2=\"15\" /><line x1=\"9\" x2=\"9\" y1=\"9\" y2=\"21\" /><line x1=\"15\" x2=\"15\" y1=\"9\" y2=\"21\" />", "swap": "<path d=\"M8 3 4 7l4 4\" /><path d=\"M4 7h16\" /><path d=\"m16 21 4-4-4-4\" /><path d=\"M20 17H4\" />", "tick": "<path d=\"M20 6 9 17l-5-5\" />", "up": "<path d=\"m5 12 7-7 7 7\" /><path d=\"M12 19V5\" />", "user": "<path d=\"M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2\" /><circle cx=\"12\" cy=\"7\" r=\"4\" />", "users": "<path d=\"M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2\" /><circle cx=\"9\" cy=\"7\" r=\"4\" /><path d=\"M22 21v-2a4 4 0 0 0-3-3.87\" /><path d=\"M16 3.13a4 4 0 0 1 0 7.75\" />", "wifi": "<path d=\"M12 20h.01\" /><path d=\"M2 8.82a15 15 0 0 1 20 0\" /><path d=\"M5 12.859a10 10 0 0 1 14 0\" /><path d=\"M8.5 16.429a5 5 0 0 1 7 0\" />", "x": "<path d=\"M18 6 6 18\" /><path d=\"m6 6 12 12\" />"})
import json as _json, os as _os
NICO = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'nourico.json')))  # Nourico-style solid set (icon/library/nourico-set)
def ic(k, s=18, sw=2):
    if k in NICO:
        return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="currentColor" class="nico" aria-hidden="true">%s</svg>' % (s, s, NICO[k])
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, min(sw, 2.2), I[k])
def sq(k, cls='', s=15):
    return '<span class="sq %s">%s</span>' % (cls, ic(k, s, 2.2))

ADMIN_NAV = [('g', 'TODAY'), ('AdminHome', 'School today', 'home', ''), ('Absent', 'Absent today', 'alert', '<span class="ct">31</span>'),
             ('g', 'SCHOOL'), ('Classes', 'Classes', 'class', '<span class="ct q">18</span>'), ('ATeachers', 'Teachers', 'users', '<span class="ct q">31</span>'), ('AStats', 'Statistics', 'chart', ''), ('AInsight', 'Insight Pro', 'alert', ''), ('History', 'History', 'clock', ''),
             ('g', 'MONEY AND INTAKE'), ('AFees', 'Fees', 'card', ''), ('AParents', 'Parent Connect', 'msg', ''), ('AAdmissions', 'Admissions', 'uplus', '<span class="ct q">9</span>'), ('AStaffPay', 'Staff pay', 'users', ''), ('AExpenses', 'Expenses', 'card', ''),
             ('g', 'OPERATIONS'), ('ABus', 'Transport', 'swap', ''), ('AStore', 'Stores', 'file', ''),
             ('g', 'SET UP'), ('ACards', 'ID cards', 'users', ''), ('Import', 'Import', 'import', ''), ('Setup', 'Setup', 'gear', ''), ('AReportSettings', 'Report card', 'card', ''), ('Help', 'Help', 'help', '')]
NET_NAV = [('g', 'LAKEVIEW GROUP'), ('NHome', 'Network', 'home', ''), ('NCampus', 'One campus', 'class', ''), ('NCompare', 'Compare', 'chart', '')]
TEACH_NAV = [('g', 'TODAY'), ('TeacherHome', 'Today', 'home', ''), ('Attendance', 'Take register', 'check', ''),
             ('g', 'MY CLASS'), ('TPupils', 'Pupils', 'users', '<span class="ct q">26</span>'), ('TTimetable', 'Timetable', 'cal', ''), ('TStats', 'Class stats', 'chart', ''),
             ('g', 'MARKS'), ('TGrades', 'Grades', 'grade', ''), ('TReports', 'Report cards', 'card', ''), ('TExams', 'Exam papers', 'file', ''), ('TCbt', 'Online test', 'pen', ''),
             ('g', 'HOMEWORK AND FEES'), ('THomework', 'Homework', 'pen', '<span class="ct q">3</span>'), ('TFees', 'Fees', 'card', ''),
             ('g', ''), ('THelp', 'Help', 'help', '')]

def nav_html(role, active):
    items = ADMIN_NAV if role == 'admin' else (NET_NAV if role == 'net' else TEACH_NAV)
    out = ''
    for it in items:
        if it[0] == 'g':
            out += '<div class="ng">%s</div>' % it[1] if it[1] else '<div style="height:8px"></div>'
            continue
        f, lab, ik, ct = it
        on = f == active
        out += '<a class="nv%s" href="%s.dc.html"%s>%s%s%s</a>' % (' on' if on else '', f, ' aria-current="page"' if on else '', sq(ik, 't'), lab, ct)
    return out

SCHOOL = ('<svg width="30" height="30" viewBox="0 0 48 48" aria-label="Model College logo" style="display:block;flex:none"><path class="mc-arch" d="M4 44V24A20 20 0 0 1 24 4H44V44Z" fill="#0a7a4b"/><circle class="mc-dot" cx="33" cy="33" r="9" fill="#efbc2c"/></svg>')
MC_CSS = """.mc-arch{transform-box:fill-box;transform-origin:100% 100%;animation:mcArch 6s ease-in-out infinite}.mc-dot{transform-box:fill-box;transform-origin:center;animation:mcDot 6s ease-in-out infinite}@keyframes mcArch{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}@keyframes mcDot{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(-6px,-6px) scale(1.08)}}"""

def top_html(role):
    if role == 'admin':
        chip, name, sub, ini, prof, notes, out, cls, n = '<span class="chip gold">ADMIN</span>', 'Mr Emmanuel Adeleke', 'School admin', 'EA', 'AProfile', 'ANotes', 'Login', '', '4'
    elif role == 'net':
        chip, name, sub, ini, prof, notes, out, cls, n = '<span class="chip gold">OWNER</span>', 'Dr Folake Adeyemi', 'Director, Lakeview Group', 'FA', 'NHome', 'NHome', 'Login', '', '3'
    else:
        chip, name, sub, ini, prof, notes, out, cls, n = '<span class="chip">CLASS CODE JSS1A7</span>', 'Mrs Chioma Okonkwo', 'Class teacher, JSS 1A', 'CO', 'TProfile', 'TNotes', 'SchoolCode', ' b', '3'
    home = 'AdminHome' if role == 'admin' else ('NHome' if role == 'net' else 'TeacherHome')
    return ('<div class="top"><div style="display:flex;align-items:center;gap:16px"><a href="' + home + '.dc.html" aria-label="Termy home" style="display:block"><img src="' + LOGO + '" alt="Termy" style="height:30px;width:auto;display:block"></a><span style="width:2px;height:26px;background:#d9e0f2"></span>'
            '<div style="display:flex;align-items:center;gap:10px">' + ('' if role == 'net' else SCHOOL) + '<span class="sch">' + ('Lakeview Group of Schools' if role == 'net' else 'Model College, Ikeja') + '</span></div>'
            '<span class="chip line"><span class="dot"></span>FIRST TERM &middot; WEEK 9</span></div>'
            '<div style="display:flex;align-items:center;gap:12px">' + chip + '<a class="bell" href="' + notes + '.dc.html" aria-label="Notifications, ' + n + ' new">' + ic('bell', 16) + '<i>' + n + '</i></a>'
            '<span style="width:2px;height:26px;background:#d9e0f2"></span><div class="who"><b>' + name + '</b><span>' + sub + '</span></div>'
            '<a class="av' + cls + '" href="' + prof + '.dc.html" aria-label="Your profile">' + ini + '</a><a class="tl" href="' + out + '.dc.html">Sign out</a></div></div>')

def side_html(role, active):
    if role == 'net':
        mini = '<div class="mini"><b>3 campuses</b>1,540 pupils, 88 teachers.<br><span style="color:#efbc2c;font-weight:700">&#8358;40,000 per extra campus</span></div>'
    elif role == 'admin':
        mini = '<div class="mini"><b>Teacher away?</b>Take over any class in two taps.<br><a class="tl" href="ATakeover.dc.html" style="color:#efbc2c">Cover a class &rarr;</a></div>'
    else:
        mini = '<div class="mini"><b>JSS 1A &middot; 26 pupils</b>Your class code is <span style="color:#efbc2c;font-weight:700">JSS1A7</span>.<br><a class="tl" href="TProfile.dc.html" style="color:#efbc2c">Your account &rarr;</a></div>'
    return '<nav class="side" aria-label="Main">%s<div class="sp"></div>%s</nav>' % (nav_html(role, active), mini)

HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>__TITLE__</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&amp;family=DM+Sans:wght@500;700;800&amp;family=Space+Grotesk:wght@500;600;700&amp;display=swap" rel="stylesheet">\n'
        '<style>__CSS__</style>\n</helmet>\n')
TAIL = '\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":1366,"height":768}}\'>\n__LOGIC__\n</script>\n</body>\n</html>\n'

ILL_CSS = '''.ill{width:150px;aspect-ratio:286/333;margin:0 auto;display:block;background:url('data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20286%20333%22%3E%3Cg%20transform=%22translate(286%200)%20scale(-1%201)%22%3E%3Cpath%20fill=%22%230d1330%22%20d=%22M%20220.116%20333.414%20C%20221.896%20333.409%20223.387%20332.065%20223.576%20330.295%20C%20223.616%20329.894%20223.636%20329.492%20223.636%20329.091%20C%20223.636%20324.688%20223.536%20320.285%20223.446%20315.881%20C%20223.446%20314.487%20223.396%20314.487%20224.659%20314.216%20C%20225.923%20313.946%20226.023%20313.865%20225.813%20312.521%20C%20224.128%20301.93%20222.436%20291.334%20220.738%20280.736%20C%20218.491%20266.874%20216.231%20253.009%20213.957%20239.141%20C%20212.185%20228.148%20210.427%20217.175%20208.681%20206.222%20C%20208.461%20204.828%20208.441%20204.828%20209.684%20204.497%20L%20210.808%20204.216%20C%20211.329%20204.086%20211.72%20204.216%20211.861%20204.788%20C%20211.941%20205.089%20211.991%20205.39%20212.082%20205.691%20C%20213.706%20211.227%20218.621%20213.344%20223.656%20210.615%20C%20224.225%20210.221%20224.989%20210.262%20225.512%20210.716%20C%20226.094%20211.098%20226.739%20211.373%20227.418%20211.528%20C%20229.777%20212.191%20232.311%20211.523%20234.037%20209.783%20C%20234.539%20209.311%20234.88%20208.88%20235.793%20209.131%20C%20239.684%20210.194%20241.741%20209.382%20244.088%20206.001%20C%20244.496%20205.355%20245.199%20204.953%20245.963%20204.928%20C%20248.658%20204.658%20250.918%20202.776%20251.67%20200.174%20C%20251.987%20199.302%20252.235%20198.406%20252.413%20197.496%20C%20252.904%20194.968%20252.884%20194.958%20255.311%20194.487%20C%20255.542%20194.487%20255.773%20194.427%20255.993%20194.377%20C%20264.76%20192.531%20273.526%20190.706%20282.282%20188.83%20C%20285.823%20188.068%20287.297%20185.761%20286.585%20182.16%20C%20286.375%20181.097%20286.094%20180.054%20285.883%20178.99%20L%20272.343%20112.28%20C%20271.691%20109.03%20271.099%20105.76%20270.387%20102.521%20C%20269.674%2099.281%20267.558%2097.857%20264.278%2098.378%20C%20262.904%2098.599%20261.54%2098.88%20260.186%2099.171%20C%20254.298%20100.404%20248.401%20101.638%20242.523%20102.932%20C%20241.66%20103.113%20241.199%20102.932%20240.888%20102.17%20C%20240.718%20101.738%20240.517%20101.317%20240.316%20100.896%20C%20235.812%2091.216%20229.993%2082.204%20223.024%2074.115%20C%20212.994%2062.621%20200.707%2054.687%20185.823%2051.046%20C%20182.603%2050.264%20179.313%2049.772%20176.033%2049.251%20C%20174.868%2049.245%20173.878%2048.396%20173.696%2047.245%20C%20173.171%2044.59%20173.226%2041.853%20173.857%2039.221%20C%20174.081%2037.486%20175.51%2036.158%20177.257%2036.061%20C%20179.455%2035.8%20181.363%2034.424%20182.304%2032.42%20C%20183.244%2030.416%20183.084%2028.069%20181.881%2026.212%20C%20181.14%2025.061%20180.915%2023.654%20181.259%2022.33%20C%20183.135%2012.929%20177.451%203.67%20168.22%201.086%20C%20164.906%200.061%20161.411%20-0.243%20157.969%200.193%20C%20154.799%200.55%20151.775%201.721%20149.193%203.594%20C%20144.18%207.083%20141.527%2013.073%20142.312%2019.13%20C%20142.432%2020.434%20142.452%2021.417%20141.309%2022.39%20C%20139.859%2023.758%20139.328%2025.84%20139.945%2027.736%20C%20140.246%2029.439%20141.251%2030.936%20142.713%2031.859%20C%20143.437%2032.291%20143.924%2033.029%20144.037%2033.865%20C%20145.04%2037.987%20147.046%2041.447%20150.878%2043.634%20C%20151.461%2043.87%20151.744%2044.534%20151.51%2045.118%20C%20150.998%2047.405%20150.075%2048.188%20147.718%2048.288%20C%20140.306%2048.629%20132.894%2048.94%20125.492%2049.381%20C%20115.07%2050.003%20104.659%2050.535%2094.218%2049.802%20C%2090.138%2049.576%2086.118%2048.717%2082.302%2047.255%20C%2070.877%2042.726%2059.892%2037.159%2049.483%2030.625%20C%2048.242%2029.827%2047.211%2028.744%2046.474%2027.465%20C%2044.95%2024.978%2043.345%2022.52%2041.6%2020.163%20C%2040.148%2018.229%2038.155%2016.77%2035.872%2015.971%20C%2034.461%2015.356%2032.926%2015.081%2031.389%2015.168%20C%2029.951%2015.362%2028.497%2014.948%2027.377%2014.025%20C%2022.027%2010.374%2016.635%206.763%2011.198%203.192%20C%209.992%202.375%208.679%201.727%207.297%201.267%20C%205.501%200.613%203.494%200.95%202.011%202.154%20C%200.527%203.358%20-0.216%205.253%200.055%207.144%20C%200.203%208.466%200.844%209.684%201.85%2010.555%20C%203.605%2012.159%205.381%2013.714%207.196%2015.249%20C%208.516%2016.372%209.896%2017.423%2011.329%2018.398%20C%2012.081%2018.87%2011.81%2019.1%2011.329%2019.201%20C%2010.006%2019.384%208.795%2020.039%207.918%2021.046%20C%206.388%2022.647%205.86%2024.958%206.544%2027.064%20C%206.755%2027.716%206.915%2028.177%205.943%2028.649%20C%202.602%2030.284%201.599%2033.072%202.933%2036.563%20C%203.274%2037.405%203.044%2037.726%202.452%2038.258%20C%20-0.236%2040.715%20-0.336%2043.945%202.151%2046.643%20C%203.807%2048.618%205.998%2050.073%208.46%2050.836%20C%2011.709%2051.831%2014.763%2053.378%2017.487%2055.409%20C%2017.999%2055.76%2018.49%2056.071%2019.072%2056.412%20C%2021.264%2057.738%2023.763%2058.474%2026.324%2058.549%20C%2027.417%2058.558%2028.476%2058.933%2029.333%2059.612%20C%2043.253%2069.491%2058.433%2077.462%2074.468%2083.313%20C%2078.312%2084.73%2082.302%2085.713%2086.364%2086.242%20C%2095.561%2087.447%20104.822%2088.087%20114.097%2088.158%20C%20117.337%2088.158%20120.587%2088.158%20123.837%2088.158%20C%20125.632%2088.158%20125.612%2088.158%20125.451%2089.853%20C%20124.819%2096.543%20124.057%20103.223%20123.626%20109.913%20C%20123.195%20116.603%20123.074%20123.193%20122.914%20129.833%20C%20122.824%20133.534%20122.914%20137.245%20122.914%20140.946%20C%20122.922%20142.101%20122.835%20143.256%20122.653%20144.396%20C%20122.041%20147.967%20121.339%20151.528%20120.647%20155.099%20C%20118.832%20165.129%20116.956%20175.159%20115.241%20185.189%20C%20113.696%20194.216%20112.292%20203.313%20110.878%20212.391%20C%20109.744%20219.723%20108.801%20227.065%20108.4%20234.457%20C%20107.969%20242.481%20107.297%20250.505%20106.815%20258.529%20C%20106.374%20265.781%20106.023%20273.033%20105.692%20280.295%20C%20105.211%20290.636%20104.749%20300.977%20104.388%20311.318%20C%20104.456%20312.778%20103.675%20314.146%20102.382%20314.828%20C%2099.112%20316.884%2095.943%20319.091%2092.843%20321.388%20C%2090.47%20323.123%2088.431%20325.274%2086.825%20327.737%20C%2086.672%20327.971%2086.531%20328.202%2086.404%20328.429%20C%2085.8%20329.516%2085.82%20330.843%2086.457%20331.911%20C%2087.093%20332.979%2088.25%20333.628%2089.493%20333.615%20L%20142.011%20333.163%20C%20143.77%20333.15%20145.244%20331.831%20145.451%20330.084%20C%20145.523%20329.592%20145.56%20329.096%20145.562%20328.6%20C%20145.622%20324.267%20145.562%20319.944%20145.472%20315.621%20C%20145.472%20314.688%20145.572%20314.136%20146.665%20314.156%20C%20147.518%20314.156%20147.758%20313.635%20147.849%20313.003%20C%20147.939%20312.371%20147.979%20311.619%20148.029%20310.927%20C%20148.541%20303.143%20148.922%20295.35%20149.423%20287.576%20C%20149.955%20279.332%20150.537%20271.097%20151.088%20262.852%20C%20151.439%20257.536%20151.79%20252.22%20152.091%20246.894%20C%20152.439%20240.191%20153.169%20233.514%20154.278%20226.894%20C%20155.702%20218.609%20156.916%20210.284%20158.24%20201.979%20C%20158.315%20201.719%20158.423%20201.47%20158.561%20201.237%20C%20158.731%20201.468%20159.012%20201.668%20159.062%20201.919%20C%20160.065%20206.603%20160.988%20211.287%20161.941%20215.961%20C%20164.97%20230.853%20167.996%20245.744%20171.018%20260.636%20C%20173.9%20274.918%20176.762%20289.211%20179.604%20303.514%20C%20180.226%20306.614%20180.828%20309.723%20181.55%20312.792%20C%20181.85%20313.507%20181.519%20314.33%20180.808%20314.638%20C%20177.999%20316.416%20175.234%20318.255%20172.513%20320.154%20C%20170.023%20321.865%20167.802%20323.938%20165.923%20326.303%20C%20165.353%20327.003%20164.84%20327.747%20164.388%20328.529%20C%20163.799%20329.628%20163.837%20330.957%20164.49%20332.019%20C%20165.143%20333.081%20166.312%20333.715%20167.558%20333.685%20Z%20M%20143.355%2030.374%20C%20143.096%2030.291%20142.851%2030.166%20142.633%2030.003%20C%20141.424%2028.87%20140.879%2027.197%20141.189%2025.57%20C%20141.458%2024.696%20141.897%2023.885%20142.483%2023.182%20C%20142.703%2022.872%20143.275%2022.811%20143.696%2022.641%20Z%20M%20170.065%20211.388%20C%20169.319%20211.578%20168.548%20211.656%20167.779%20211.618%20C%20166.247%20211.538%20164.974%20210.411%20164.709%20208.9%20C%20164.248%20206.944%20163.837%20204.988%20163.435%20203.023%20C%20161.202%20191.816%20158.969%20180.615%20156.735%20169.422%20C%20154.321%20157.385%20151.891%20145.349%20149.443%20133.313%20C%20149.122%20131.718%20148.741%20130.144%20148.511%20128.539%20C%20148.069%20125.46%20149.052%20124.075%20152.121%20123.434%20C%20160.955%20121.568%20169.791%20119.716%20178.631%20117.877%20C%20186.936%20116.132%20195.241%20114.376%20203.546%20112.611%20C%20205.091%20112.29%20205.101%20112.3%20205.873%20113.664%20C%20206.247%20114.333%20206.598%20115.002%20206.926%20115.67%20C%20207.718%20117.315%20207.718%20117.395%20205.923%20117.787%20C%20197.608%20119.522%20189.293%20121.217%20180.978%20122.962%20C%20172.663%20124.707%20164.519%20126.433%20156.284%20128.178%20L%20156.063%20128.228%20C%20154.057%20128.729%20154.057%20128.76%20154.448%20130.715%20C%20156.575%20141.307%20158.705%20151.899%20160.838%20162.491%20C%20163.579%20176.112%20166.321%20189.729%20169.062%20203.343%20C%20169.068%20203.42%20169.068%20203.497%20169.062%20203.574%20C%20169.524%20205.901%20169.544%20205.931%20171.961%20205.43%20L%20209.795%20197.406%20L%20216.364%20196.042%20C%20217.809%20195.751%20217.809%20195.761%20217.779%20197.155%20L%20217.779%20197.626%20C%20217.558%20201.478%20217.558%20201.478%20213.847%20202.24%20Z%20M%20200.025%20105.66%20C%20200.072%20105.462%20200.15%20105.272%20200.256%20105.098%20C%20200.457%20105.194%20200.64%20105.323%20200.798%20105.48%20C%20201.801%20107.014%20202.804%20108.569%20203.807%20110.114%20C%20204.198%20110.705%20204.078%20111.117%20203.405%20111.297%20C%20200.166%20112.39%20199.925%20112.23%20199.975%20108.89%20C%20199.975%20108.659%20199.975%20108.428%20199.975%20108.198%20L%20199.975%20108.198%20C%20200.015%20107.355%20199.995%20106.513%20200.025%20105.66%20Z%20M%20243.376%20104.055%20C%20250.316%20102.591%20257.267%20101.143%20264.228%2099.712%20C%20267.097%2099.131%20268.551%20100.134%20269.163%20103.092%20C%20270.116%20107.696%20271.009%20112.32%20271.951%20116.934%20C%20276.157%20137.663%20280.363%20158.392%20284.569%20179.121%20C%20284.77%20180.124%20285.021%20181.067%20285.231%20182.05%20C%20285.903%20185.299%20284.89%20186.874%20281.661%20187.556%20L%20264.208%20191.227%20C%20260.968%20191.909%20257.729%20192.641%20254.479%20193.333%20C%20253.004%20193.654%20252.964%20193.604%20252.924%20192.019%20C%20252.924%20191.548%20252.924%20191.087%20252.924%20190.625%20C%20252.924%20187.616%20252.523%20188.178%20255.362%20187.546%20C%20262.663%20185.911%20269.995%20184.407%20277.317%20182.842%20C%20277.699%20182.762%20278.08%20182.712%20278.461%20182.621%20C%20279.354%20182.411%20279.695%20181.969%20279.464%20180.956%20C%20278.591%20176.884%20277.829%20172.782%20277.007%20168.699%20C%20274.078%20154.256%20271.146%20139.813%20268.21%20125.369%20C%20266.993%20119.405%20265.773%20113.433%20264.549%20107.456%20C%20264.489%20107.155%20264.469%20106.844%20264.399%20106.543%20C%20264.368%20106.189%20264.171%20105.872%20263.868%20105.687%20C%20263.565%20105.503%20263.192%20105.474%20262.864%20105.61%20C%20260.597%20106.112%20258.33%20106.613%20256.064%20107.034%20C%20252.433%20107.777%20248.792%20108.469%20245.181%20109.261%20C%20244.863%20109.398%20244.5%20109.382%20244.195%20109.218%20C%20243.89%20109.054%20243.677%20108.759%20243.616%20108.418%20C%20243.275%20107.415%20242.854%20106.553%20242.493%20105.62%20C%20242.132%20104.687%20242.192%20104.296%20243.376%20104.055%20Z%20M%20231.69%2088.067%20C%20233.235%2090.735%20234.89%2093.353%20236.334%2096.091%20C%20239.935%20102.922%20243.285%20109.873%20245.211%20117.415%20C%20246.438%20122.514%20247.356%20127.682%20247.959%20132.892%20C%20248.992%20141.662%20249.564%20150.481%20249.674%20159.311%20C%20249.554%20162.561%20249.504%20166.583%20249.223%20170.585%20C%20249.012%20173.444%20249.895%20176.092%20250.356%20178.81%20C%20251.335%20183.897%20251.713%20189.081%20251.48%20194.256%20C%20251.323%20196.173%20250.943%20198.065%20250.346%20199.893%20C%20249.835%20201.739%20248.317%20203.132%20246.435%20203.484%20C%20245.331%20203.715%20245.221%20203.644%20245.321%20202.571%20C%20245.502%20200.655%20245.713%20198.73%20245.783%20196.804%20C%20245.765%20195.881%20245.647%20194.963%20245.432%20194.066%20C%20245.432%20193.895%20245.081%20193.614%20244.98%20193.644%20C%20244.73%20193.725%20244.358%20193.935%20244.338%20194.126%20C%20244.273%20194.736%20244.273%20195.351%20244.338%20195.961%20C%20244.594%20198.584%20244.335%20201.231%20243.576%20203.755%20C%20242.924%20205.921%20241.67%20207.646%20239.253%20208.138%20C%20238.727%20208.255%20238.186%20208.292%20237.648%20208.248%20C%20235.953%20208.058%20235.713%20207.677%20236.294%20206.022%20C%20237.24%20202.994%20237.634%20199.821%20237.458%20196.653%20C%20237.485%20196.344%20237.444%20196.032%20237.337%20195.741%20C%20237.227%20195.5%20236.956%20195.179%20236.736%20195.169%20C%20236.515%20195.159%20236.184%20195.5%20236.154%20195.721%20C%20236.064%20196.332%20236.154%20196.964%20236.154%20197.566%20C%20235.903%20199.943%20235.723%20202.33%20235.301%20204.678%20C%20235.055%20205.809%20234.599%20206.884%20233.957%20207.847%20C%20232.463%20210.141%20229.553%20211.053%20227.016%20210.024%20C%20225.823%20209.522%20225.642%20209.131%20226.264%20207.927%20C%20228.039%20204.477%20228.501%20200.746%20228.732%20196.944%20C%20228.802%20196.566%20228.802%20196.179%20228.732%20195.801%20C%20228.631%20195.49%20228.3%20195.249%20228.08%20194.978%20C%20227.869%20195.249%20227.508%20195.5%20227.468%20195.801%20C%20227.137%20198.238%20227.016%20200.726%20226.525%20203.133%20C%20226.189%20204.713%20225.575%20206.222%20224.709%20207.586%20C%20222.192%20211.598%20217.177%20211.548%20214.519%20207.666%20C%20214.286%20207.362%20214.1%20207.023%20213.967%20206.663%20C%20213.706%20205.811%20213.516%20204.928%20213.295%20204.056%20C%20214.399%20203.755%20215.492%20203.414%20216.595%20203.173%20C%20216.796%20203.123%20217.107%20203.434%20217.307%20203.634%20C%20217.979%20204.296%20218.31%20203.735%20218.451%20203.233%20C%20218.635%20202.404%20218.759%20201.563%20218.822%20200.716%20C%20219.351%20197.432%20219.446%20194.094%20219.103%20190.786%20C%20219.069%20190.404%20219.008%20190.026%20218.922%20189.652%20C%20218.661%20188.83%20217.989%20188.529%20217.307%20189.051%20C%20216.214%20189.903%20215.221%20190.886%20214.158%20191.779%20C%20213.095%20192.671%20211.821%20193.785%20210.547%20194.677%20C%20209.27%20195.577%20207.735%20196.035%20206.174%20195.981%20C%20203.225%20195.881%20201.771%20193.263%20203.345%20190.756%20C%20204.026%20189.722%20204.839%20188.781%20205.763%20187.957%20C%20208.169%20185.663%20210.215%20183.019%20211.831%20180.114%20C%20213.103%20177.996%20214.496%20175.953%20216.003%20173.995%20C%20216.586%20173.283%20216.902%20172.389%20216.896%20171.468%20C%20216.836%20165.911%20216.896%20160.344%20216.715%20154.788%20C%20216.479%20146.373%20215.587%20137.989%20214.047%20129.712%20C%20213.119%20125.643%20211.641%20121.719%20209.654%20118.047%20C%20207.869%20114.457%20205.833%20111.026%20203.817%20107.516%20C%20202.814%20105.73%20203.044%20105.991%20204.409%20105.028%20C%20207.307%20103.022%20210.246%20101.016%20213.185%2099.01%20C%20218.354%2095.48%20223.526%2091.959%20228.701%2088.448%20C%20229.083%2088.188%20229.494%2087.967%20229.865%2087.686%20C%20230.627%2087.024%20231.199%2087.245%20231.69%2088.067%20Z%20M%20145.311%2033.183%20C%20145.221%2032.711%20145.141%2032.179%20145.08%2031.748%20C%20144.774%2029.187%20144.815%2026.596%20145.201%2024.045%20C%20145.472%2022.109%20145.772%2020.033%20146.134%2018.027%20C%20146.424%2016.402%20146.565%2016.412%20148.14%2016.783%20C%20152.345%2017.798%20156.686%2018.137%20160.998%2017.786%20C%20163.624%2017.691%20166.195%2017.005%20168.521%2015.78%20C%20169.173%2015.399%20169.464%2015.469%20169.524%2016.282%20C%20169.614%2017.596%20169.744%2018.9%20169.925%2020.193%20C%20170.243%2022.263%20171.07%2024.22%20172.332%2025.891%20C%20173.225%2027.114%20173.255%2027.104%20174.499%2026.322%20C%20174.94%2026.012%20175.403%2025.734%20175.883%2025.489%20C%20176.898%2024.971%20178.09%2024.932%20179.137%2025.382%20C%20180.184%2025.831%20180.976%2026.724%20181.299%2027.816%20C%20181.905%2029.648%20181.469%2031.665%20180.16%2033.083%20C%20178.85%2034.501%20176.875%2035.096%20175%2034.637%20L%20175%2034.637%20C%20174.449%2034.514%20173.872%2034.629%20173.41%2034.953%20C%20172.948%2035.278%20172.644%2035.782%20172.573%2036.342%20L%20172.573%2036.342%20C%20172.332%2039.963%20172.051%2043.584%20171.921%2047.205%20C%20171.899%2048.828%20171.431%2050.414%20170.567%2051.788%20C%20168.631%2055.017%20165.395%2057.251%20161.69%2057.917%20C%20159.312%2058.474%20156.811%2057.868%20154.95%2056.285%20C%20153.09%2054.702%20152.093%2052.329%20152.262%2049.893%20C%20152.208%2049.184%20152.72%2048.557%20153.425%2048.468%20C%20155.291%2047.967%20157.157%2047.465%20158.982%2046.894%20C%20161.257%2046.123%20163.357%2044.91%20165.161%2043.323%20C%20165.518%2043.032%20165.835%2042.695%20166.103%2042.32%20C%20166.204%2042.121%20166.204%2041.887%20166.103%2041.688%20C%20165.952%2041.533%20165.735%2041.462%20165.522%2041.497%20C%20165.171%2041.65%20164.835%2041.834%20164.519%2042.049%20C%20157.357%2046.302%20147.498%2043.644%20145.311%2033.183%20Z%20M%20150.727%2050.133%20C%20150.795%2050.268%20150.849%2050.409%20150.888%2050.555%20C%20151.018%2051.317%20151.068%2052.089%20151.259%2052.832%20C%20152.03%2056.521%20155.206%2059.218%20158.972%2059.381%20C%20164.258%2059.762%20168.14%2057.275%20171.239%2053.263%20C%20171.52%2052.892%20171.72%2052.47%20171.991%2052.089%20C%20172.158%2051.895%20172.342%2051.717%20172.543%2051.558%20C%20172.62%2051.77%20172.661%2051.994%20172.663%2052.22%20C%20172.38%2054.201%20171.978%2056.164%20171.46%2058.097%20C%20170.483%2061.346%20169.318%2064.534%20167.969%2067.646%20C%20163.863%2076.813%20158.583%2085.407%20152.262%2093.213%20C%20152.061%2093.443%20151.891%2093.704%20151.69%2093.935%20C%20151.098%2094.607%20150.928%2094.607%20150.687%2093.744%20C%20150.136%2091.498%20149.554%2089.261%20149.133%2086.984%20C%20147.943%2080.534%20147.302%2073.994%20147.217%2067.435%20C%20147.217%2066.813%20147.217%2066.202%20147.217%2065.58%20L%20147.086%2065.58%20C%20147.558%2062.149%20147.919%2058.699%20148.551%2055.299%20C%20148.972%2053.66%20149.539%2052.062%20150.246%2050.525%20C%20150.326%2050.324%20150.567%2050.244%20150.727%2050.133%20Z%20M%203.696%2010.474%20C%202.901%209.749%202.254%208.877%201.79%207.907%20C%200.617%205.279%202.532%202.42%205.802%202.35%20C%207.292%202.52%208.709%203.088%209.904%203.995%20C%2013.716%206.462%2017.514%208.956%2021.299%2011.477%20C%2023.154%2012.711%2024.99%2013.985%2026.805%2015.279%20C%2027.628%2015.86%2027.618%2016.091%2026.725%2016.522%20C%2024.07%2017.761%2021.607%2019.376%2019.413%2021.317%20C%2019.24%2021.519%2018.994%2021.644%2018.729%2021.665%20C%2018.463%2021.686%2018.201%2021.6%2017.999%2021.427%20C%2013.094%2017.927%208.079%2014.597%203.696%2010.474%20Z%20M%2012.974%2020.565%20C%2014.582%2020.848%2016.082%2021.562%2017.317%2022.631%20C%2017.522%2022.922%2017.582%2023.293%2017.477%2023.634%20C%2017.309%2023.985%2017.111%2024.32%2016.885%2024.637%20C%2016.194%2025.789%2016.078%2027.197%2016.572%2028.447%20C%2017.065%2029.697%2018.111%2030.646%2019.403%2031.016%20C%2020.224%2031.258%2021.058%2031.455%2021.9%2031.608%20C%2023.044%2031.387%2024.197%2031.227%2025.311%2030.946%20C%2025.563%2030.836%2025.852%2030.852%2026.091%2030.988%20C%2026.33%2031.124%2026.49%2031.365%2026.524%2031.638%20C%2026.897%2032.8%2026.708%2034.069%2026.012%2035.072%20C%2025.316%2036.075%2024.193%2036.696%2022.974%2036.753%20C%2021.97%2036.78%2020.972%2036.595%2020.045%2036.212%20C%2016.374%2034.756%2013.015%2032.615%2010.145%2029.903%20C%209.198%2029.003%208.453%2027.912%207.959%2026.703%20C%207.377%2025.174%207.657%2023.451%208.692%2022.184%20C%209.727%2020.918%2011.359%2020.3%2012.974%2020.565%20Z%20M%205.07%2030.815%20C%206.514%2029.391%207.507%2029.391%209.012%2030.755%20C%2011.975%2033.48%2015.394%2035.662%2019.112%2037.205%20C%2021.369%2038.137%2022.121%2039.321%2021.68%2041.217%20C%2021.238%2043.112%2019.674%2044.226%2017.156%2044.226%20C%2016.458%2044.097%2015.771%2043.916%2015.1%2043.684%20C%2011.801%2042.562%208.766%2040.777%206.183%2038.438%20C%205.287%2037.582%204.565%2036.56%204.057%2035.429%20C%203.327%2033.838%203.74%2031.955%205.07%2030.815%20Z%20M%202.833%2045.118%20C%201.524%2043.584%201.524%2041.326%202.833%2039.792%20C%203.716%2038.789%204.187%2038.729%205.351%2039.532%20C%207.143%2040.86%209.005%2042.092%2010.927%2043.223%20C%2012.648%2044.08%2014.424%2044.821%2016.243%2045.439%20C%2016.775%2045.542%2017.235%2045.872%2017.501%2046.343%20C%2017.768%2046.814%2017.814%2047.378%2017.628%2047.887%20C%2017.186%2049.732%2015.622%2050.765%2012.613%2050.695%20C%208.781%2050.093%205.302%2048.109%202.833%2045.118%20Z%20M%20103.134%2084.958%20C%20103.054%2086.332%20103.014%2086.422%20101.62%2086.322%20C%2097.347%2086.021%2093.164%2085.63%2088.932%2085.239%20C%2079.774%2084.406%2071.459%2080.866%2063.174%2077.215%20C%2051.549%2072.147%2040.48%2065.888%2030.145%2058.539%20C%2028.983%2057.674%2027.581%2057.191%2026.133%2057.154%20C%2022.171%2056.994%2018.962%2054.968%2015.852%2052.751%20C%2015.281%2052.34%2015.481%2052.119%2015.963%2051.748%20C%2016.823%2051.257%2017.576%2050.598%2018.179%2049.812%20C%2018.704%2048.877%2018.957%2047.814%2018.911%2046.743%20C%2018.747%2046.014%2019.191%2045.286%2019.914%2045.098%20C%2022.502%2043.935%2023.475%2042.169%2022.924%2039.341%20C%2022.753%2038.338%2023.024%2038.228%2023.836%2037.967%20C%2027.176%2036.884%2028.28%2034.958%2027.848%2031.407%20C%2027.788%2030.916%2027.317%2030.334%2027.949%2029.943%20C%2028.477%2029.666%2029.023%2029.424%2029.584%2029.221%20C%2029.673%2029.73%2029.713%2030.248%2029.704%2030.765%20C%2029.11%2034.983%2030.559%2039.233%2033.606%2042.21%20C%2033.974%2042.597%2034.392%2042.934%2034.849%2043.213%20C%2035.11%2043.313%2035.404%2043.267%2035.622%2043.092%20C%2035.75%2042.837%2035.75%2042.535%2035.622%2042.28%20C%2035.382%2041.973%2035.11%2041.694%2034.809%2041.447%20C%2031.399%2038.037%2030.506%2033.915%2031.449%2029.291%20C%2031.62%2028.468%2031.91%2027.656%2032.071%2026.833%20C%2032.118%2026.599%2032.021%2026.36%2031.826%2026.223%20C%2031.63%2026.086%2031.372%2026.078%2031.168%2026.202%20C%2030.566%2026.553%2030.015%2026.984%2029.453%2027.385%20C%2027.525%2028.834%2025.227%2029.71%2022.823%2029.913%20C%2022.446%2029.977%2022.063%2030.007%2021.68%2030.003%20C%2020.185%2029.832%2018.721%2029.552%2018.019%2027.997%20C%2017.468%2026.662%2017.799%2025.125%2018.851%2024.135%20C%2021.99%2020.259%2026.368%2017.581%2031.249%2016.553%20C%2032.547%2016.418%2033.858%2016.601%2035.07%2017.084%20C%2037.372%2017.835%2039.377%2019.295%2040.797%2021.257%20C%2042.562%2023.684%2044.077%2026.272%2045.812%2028.779%20C%2046.303%2029.643%2046.965%2030.397%2047.758%2030.996%20C%2059.135%2038.404%2071.295%2044.533%2084.017%2049.271%20C%2086.698%2050.221%2089.495%2050.808%2092.332%2051.016%20C%2095.722%2051.287%2099.122%2051.357%20102.513%2051.518%20C%20102.904%2051.518%20103.295%2051.518%20103.676%2051.518%20C%20104.99%2051.588%20105.01%2051.598%20105%2052.832%20C%20105%2053.684%20104.92%2054.527%20104.87%2055.379%20L%20104.87%2055.379%20L%20103.686%2075.51%20C%20103.495%2078.669%20103.365%2081.829%20103.134%2084.988%20Z%20M%20125.431%20103.644%20C%20125.936%2094.932%20127.144%2086.274%20129.042%2077.756%20C%20129.193%2077.145%20129.784%2076.182%20128.872%2075.941%20C%20127.778%2075.64%20127.869%2076.834%20127.718%2077.506%20C%20127.167%2080.063%20126.715%2082.651%20126.174%2085.219%20C%20125.873%2086.663%20125.782%2086.793%20124.388%2086.793%20C%20118.511%2086.793%20112.633%2086.793%20106.765%2086.613%20C%20104.418%2086.533%20104.358%2086.934%20104.529%2084.055%20C%20105.12%2073.885%20105.752%2063.704%20106.364%2053.534%20C%20106.337%2053.147%20106.384%2052.759%20106.504%2052.39%20C%20106.737%2052.044%20107.045%2051.755%20107.407%2051.548%20C%20107.578%2051.437%20107.859%2051.548%20108.089%2051.548%20C%20111.72%2051.417%20115.351%2051.347%20118.982%2051.156%20C%20125.923%2050.775%20132.854%2050.294%20139.794%2049.913%20C%20142.503%2049.772%20145.211%2049.772%20147.909%2049.702%20C%20148.571%2049.702%20148.912%2049.863%20148.621%2050.635%20C%20145.883%2057.716%20145.712%2065.078%20146.083%2072.541%20C%20146.451%2079.789%20147.54%2086.983%20149.333%2094.015%20C%20149.604%2095.098%20149.273%2095.49%20148.33%2095.921%20C%20146.203%2096.845%20144.861%2098.98%20144.95%20101.297%20C%20144.88%20104.617%20144.95%20107.937%20144.95%20111.257%20C%20144.95%20112.591%20145.11%20112.711%20146.424%20112.761%20C%20147.738%20112.812%20148.892%20112.761%20150.136%20112.761%20C%20150.908%20112.761%20151.259%20112.38%20151.259%20111.618%20C%20151.259%20110.615%20151.329%20109.612%20151.259%20108.609%20C%20151.044%20107.523%20151.748%20106.469%20152.834%20106.252%20C%20154.936%20105.463%20156.366%20103.498%20156.471%20101.255%20C%20156.576%2099.012%20155.335%2096.922%20153.315%2095.941%20C%20152.312%2095.47%20152.493%2095.149%20153.044%2094.477%20C%20156.765%2089.939%20160.119%2085.113%20163.074%2080.043%20C%20166.562%2074.298%20169.469%2068.22%20171.75%2061.899%20C%20172.973%2058.645%20173.749%2055.24%20174.057%2051.778%20C%20174.158%2050.384%20174.198%2050.354%20175.331%2050.484%20C%20189.775%2052.139%20202.663%2057.345%20213.757%2066.844%20C%20219.628%2071.998%20224.833%2077.864%20229.253%2084.306%20C%20230.407%2085.951%20230.256%2085.66%20228.752%2086.683%20L%20205.943%20102.19%20C%20204.689%20103.042%20203.416%20103.885%20202.152%20104.727%20L%20201.951%20104.727%20C%20198.827%20100.078%20195.047%2095.906%20190.727%2092.34%20C%20190.296%2091.989%20189.373%2091.548%20189.203%2091.708%20C%20188.42%2092.43%20189.413%2092.842%20189.694%2093.393%20C%20190.798%2095.52%20192.011%2097.586%20192.954%2099.783%20C%20194.539%20103.464%20195.963%20107.225%20197.407%20110.966%20C%20197.979%20112.41%20197.919%20112.501%20196.404%20112.812%20L%20176.234%20117.004%20C%20167.916%20118.729%20159.607%20120.461%20151.309%20122.2%20C%20148.22%20122.852%20146.595%20124.918%20147.066%20128.067%20C%20147.618%20131.809%20148.481%20135.5%20149.213%20139.201%20C%20149.423%20140.264%20149.664%20141.317%20149.875%20142.38%20C%20150.015%20143.113%20149.805%20143.584%20148.942%20143.534%20C%20148.481%20143.534%20148.019%20143.534%20147.548%20143.484%20C%20140.306%20143.016%20133.061%20142.544%20125.812%20142.069%20C%20124.348%20141.979%20124.278%20141.949%20124.258%20140.445%20C%20124.258%20136.593%20124.258%20132.731%20124.258%20128.87%20L%20124.057%20128.87%20C%20124.529%20120.455%20124.789%20112.029%20125.431%20103.644%20Z%20M%20216.354%20312.832%20C%20215.973%20312.832%20215.582%20312.832%20215.201%20312.832%20L%20185.06%20312.832%20C%20183.054%20312.832%20182.994%20312.832%20182.573%20310.776%20C%20181.122%20303.661%20179.684%20296.55%20178.26%20289.442%20C%20176.455%20280.448%20174.646%20271.448%20172.834%20262.441%20C%20169.524%20246.018%20166.2%20229.606%20162.864%20213.203%20C%20160.777%20203.002%20158.591%20192.812%20156.485%20182.611%20C%20156.199%20181.091%20155.461%20179.693%20154.368%20178.599%20C%20153.118%20177.335%20151.844%20176.095%20150.547%20174.878%20C%20150.145%20174.522%20149.678%20174.247%20149.173%20174.066%20C%20148.992%20173.995%20148.621%20174.236%20148.44%20174.437%20C%20148.26%20174.637%20148.44%20174.898%20148.571%20175.039%20C%20148.701%20175.179%20149.173%20175.51%20149.453%20175.771%20C%20150.747%20176.984%20152.051%20178.188%20153.315%20179.442%20C%20154.249%20180.38%20154.884%20181.573%20155.141%20182.872%20C%20156.003%20186.944%20157.056%20190.986%20157.708%20195.099%20C%20157.822%20196.864%20157.666%20198.636%20157.247%20200.355%20C%20155.482%20211.388%20153.636%20222.421%20151.921%20233.454%20C%20151.429%20236.654%20151.239%20239.903%20151.008%20243.133%20C%20150.597%20249.071%20150.286%20255.009%20149.895%20260.946%20C%20149.353%20269.342%20148.761%20277.737%20148.22%20286.142%20C%20147.849%20291.919%20147.528%20297.707%20147.217%20303.484%20C%20147.056%20306.182%20146.866%20308.88%20146.745%20311.579%20C%20146.745%20312.451%20146.344%20312.852%20145.482%20312.832%20C%20144.94%20312.832%20144.398%20312.832%20143.857%20312.832%20L%20126.003%20312.832%20L%20126.003%20312.782%20L%20108.38%20312.782%20L%20106.765%20312.782%20C%20106.083%20312.782%20105.762%20312.421%20105.762%20311.779%20C%20105.762%20311.137%20105.762%20310.696%20105.762%20310.164%20C%20106.197%20300.515%20106.635%20290.866%20107.076%20281.217%20C%20107.377%20274.818%20107.688%20268.409%20108.079%20262.01%20C%20108.711%20251.368%20109.223%20240.716%20110.135%20230.094%20C%20110.757%20222.802%20111.851%20215.54%20112.944%20208.288%20C%20114.348%20198.98%20115.893%20189.693%20117.508%20180.415%20C%20119.163%20170.906%20120.968%20161.438%20122.703%20151.949%20C%20123.134%20149.592%20123.556%20147.235%20124.007%20144.928%20C%20124.288%20143.494%20124.358%20143.404%20125.823%20143.484%20C%20128.681%20143.614%20131.53%20143.815%20134.388%20143.995%20L%20147.799%20144.848%20L%20148.26%20144.848%20C%20150.396%20144.978%20150.406%20144.968%20150.828%20147.024%20C%20151.61%20150.876%20152.372%20154.738%20153.145%20158.599%20C%20155.391%20169.713%20157.631%20180.833%20159.865%20191.959%20C%20160.894%20197.095%20161.918%20202.24%20162.934%20207.396%20C%20163.054%20207.997%20163.195%20208.599%20163.365%20209.191%20C%20164.107%20211.829%20165.943%20213.203%20168.681%20212.952%20C%20170.745%20212.676%20172.794%20212.294%20174.82%20211.809%20L%20199.072%20206.794%20C%20200.547%20206.493%20200.667%20206.563%20200.888%20207.957%20C%20202.633%20218.93%20204.378%20229.903%20206.124%20240.876%20C%20207.749%20250.906%20209.414%20260.987%20211.028%20271.037%20C%20212.483%20280.064%20213.897%20289.181%20215.331%20298.249%20C%20216.033%20302.672%20216.766%20307.085%20217.478%20311.508%20C%20217.708%20312.732%20217.708%20312.762%20216.364%20312.832%20Z%20M%20151.349%2028.829%20L%20151.349%2025.67%20C%20151.349%2024.955%20150.77%2024.376%20150.055%2024.376%20L%20150.055%2024.376%20C%20149.339%2024.376%20148.757%2024.954%20148.751%2025.67%20L%20148.751%2028.829%20C%20148.751%2029.55%20149.335%2030.133%20150.055%2030.133%20L%20150.055%2030.133%20C%20150.771%2030.128%20151.349%2029.546%20151.349%2028.829%20Z%20M%20160.166%2028.829%20L%20160.166%2025.67%20C%20160.166%2024.955%20159.586%2024.376%20158.872%2024.376%20L%20158.872%2024.376%20C%20158.157%2024.376%20157.578%2024.955%20157.578%2025.67%20L%20157.578%2028.829%20C%20157.578%2029.546%20158.156%2030.128%20158.872%2030.133%20L%20158.872%2030.133%20C%20159.217%2030.133%20159.547%2029.996%20159.79%2029.751%20C%20160.033%2029.506%20160.168%2029.174%20160.166%2028.829%20Z%22/%3E%3C/g%3E%3C/svg%3E') center/contain no-repeat}
.empty .ill{width:140px;margin:0 auto 4px}'''

CHT_JS = ("(function(){if(window.__chtDrag)return;window.__chtDrag=1;var dg=null;"
 "function pts(c){return c.querySelectorAll('.pt:not(.last)');}"
 "function set(c,i){var P=pts(c),p=P[i],h=c.querySelector('.pt.last'),v=c.querySelector('.vl');if(!p||!h||!v)return;"
 "h.style.left=p.style.left;h.style.top=p.style.top;v.style.left=p.style.left;v.style.top=p.style.top;"
 "var l=p.getAttribute('data-l'),t=p.getAttribute('data-v');v.textContent=(l?l+' \\u00b7 ':'')+t;"
 "v.classList.toggle('lf',i<(P.length-1)*.3);h.setAttribute('aria-valuenow',i+1);h.setAttribute('aria-valuetext',(l?l+', ':'')+t);h.__i=i;}"
 "function at(c,x){var r=c.querySelector('.pl').getBoundingClientRect(),n=pts(c).length,f=Math.max(0,Math.min(1,(x-r.left)/r.width));set(c,Math.round(f*(n-1)));}"
 "document.addEventListener('pointerdown',function(e){var h=e.target.closest&&e.target.closest('.cht .pt.last');if(!h)return;e.preventDefault();"
 "dg=h.closest('.cht');h.classList.add('dg');try{h.setPointerCapture(e.pointerId);}catch(x){}h.focus();});"
 "document.addEventListener('pointermove',function(e){if(dg)at(dg,e.clientX);});"
 "function up(){if(dg){var h=dg.querySelector('.pt.last');if(h)h.classList.remove('dg');dg=null;}}"
 "document.addEventListener('pointerup',up);document.addEventListener('pointercancel',up);"
 "document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.cht .pt.last')){e.preventDefault();e.stopPropagation();}},true);"
 "document.addEventListener('keydown',function(e){var h=e.target.closest&&e.target.closest('.cht .pt.last');if(!h)return;var c=h.closest('.cht'),n=pts(c).length,i=h.__i==null?n-1:h.__i;"
 "var k=e.key;if(k==='ArrowLeft'||k==='ArrowDown')i--;else if(k==='ArrowRight'||k==='ArrowUp')i++;else if(k==='Home')i=0;else if(k==='End')i=n-1;else return;"
 "e.preventDefault();set(c,Math.max(0,Math.min(n-1,i)));});})();")

# Keeps typing focus when a repeated list (sc-for) is rebuilt on every keystroke
FOCUS_JS = ("(function(){if(window.__keepFocus)return;window.__keepFocus=1;var rec=null;"
 "function key(el){return el.tagName+'|'+(el.getAttribute('aria-label')||el.getAttribute('placeholder')||el.className||'');}"
 "function all(tag,k){var a=document.getElementsByTagName(tag),r=[];for(var i=0;i<a.length;i++)if(key(a[i])===k)r.push(a[i]);return r;}"
 "document.addEventListener('input',function(e){var el=e.target;if(!el||!/^(INPUT|TEXTAREA)$/.test(el.tagName))return;var k=key(el);rec={el:el,tag:el.tagName,k:k,i:all(el.tagName,k).indexOf(el),s:el.selectionStart,e:el.selectionEnd};},true);"
 "document.addEventListener('focusin',function(e){if(rec&&e.target!==rec.el)rec=null;},true);"
 "new MutationObserver(function(){if(!rec||document.contains(rec.el))return;var n=all(rec.tag,rec.k)[rec.i];if(!n)return;rec.el=n;try{n.focus({preventScroll:true});if(rec.s!=null)n.setSelectionRange(rec.s,rec.e);}catch(x){}}).observe(document.documentElement,{childList:true,subtree:true});"
 "})();")
def write(name, title, css, inner, logic):
    if not logic:
        logic = 'class Component extends DCLogic { renderVals(){ return {}; } }'
    if 'class="cht"' in inner and CHT_JS not in logic:
        logic = CHT_JS + '\n' + logic
    if 'onInput=' in inner and FOCUS_JS not in logic:
        logic = FOCUS_JS + '\n' + logic
    inner = sentence_labels(inner)
    if 'class="ill"' in inner:
        css = css + ILL_CSS
    html = HEAD.replace('__TITLE__', title).replace('__CSS__', MC_CSS + CSS + css + SHAD + PURE + SOFT) + inner + TAIL.replace('__LOGIC__', logic)
    open(os.path.join(OUT, name + '.dc.html'), 'w').write(html)
    return name

def screen(name, role, active, eyebrow, h1, acts, body, logic='', state='{}', css='', title=None):
    """Write one 1366x768 board in the app shell."""
    title = title or ('Termy ' + h1)
    if logic:
        logic = logic.replace('__STATE__', state)
    inner = ('<div class="app">' + top_html(role) + '<div style="flex:1;min-height:0;display:flex">' + side_html(role, active) + '<main class="main">'
             '<div class="hd"><div><div class="eb">' + eyebrow + '</div><h1 class="t">' + h1 + '</h1></div><div class="acts">' + acts + '</div></div>' + body + '</main></div></div>')
    return write(name, title, css, inner, logic)

def crumb(*parts):
    """crumb(('Classes','Classes'), 'JSS 1C') -> linked breadcrumb for the eyebrow."""
    out = []
    for p in parts:
        out.append('<a href="%s.dc.html">%s</a>' % (p[1], p[0].upper()) if isinstance(p, tuple) else '<span>%s</span>' % p.upper())
    return '<i>/</i>'.join(out)

# ---------- components ----------
def kpi(label, value, sub='', tone='', href=None, icon=None, style='', small=''):
    """Consistent KPI card. tone: '', 'bl', 'nv2'."""
    tag = 'a' if href else 'div'
    isq = ''
    if icon:
        isq = sq(icon, 'w' if tone == 'bl' else ('gd' if tone == 'nv2' else 't'), 14)
    h = ' href="%s.dc.html"' % href if href else ''
    st = ' style="%s"' % style if style else ''
    return ('<' + tag + ' class="c k ' + tone + '"' + h + st + '><div class="kt"><span class="lb">' + label + '</span>' + isq + '</div>'
            '<div><div class="kv"><span class="big">' + value + '</span>' + ('<span class="sub">' + small + '</span>' if small else '') + '</div>'
            + ('<div class="sub" style="margin-top:2px">' + sub + '</div>' if sub else '') + '</div></' + tag + '>')

def pct(v):
    return ('%.2f' % v).rstrip('0').rstrip('.') + '%'

def LGRAD(gid, color):
    return ('<defs><linearGradient id="' + gid + '" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="100" y2="0"><stop offset="0" stop-color="' + color + '" stop-opacity="0"/><stop offset=".18" stop-color="' + color + '" stop-opacity=".55"/><stop offset=".5" stop-color="' + color + '" stop-opacity="1"/><stop offset=".82" stop-color="' + color + '" stop-opacity=".55"/><stop offset="1" stop-color="' + color + '" stop-opacity="0"/></linearGradient></defs>')

def smooth_path(P, t=0.18):
    """Catmull-Rom style smooth curve through points, as an SVG path."""
    d = 'M%.2f,%.2f' % P[0]
    for i in range(len(P) - 1):
        p0 = P[i - 1] if i > 0 else P[i]; p1 = P[i]; p2 = P[i + 1]; p3 = P[i + 2] if i + 2 < len(P) else P[i + 1]
        c1 = (p1[0] + (p2[0] - p0[0]) * t, p1[1] + (p2[1] - p0[1]) * t)
        c2 = (p2[0] - (p3[0] - p1[0]) * t, p2[1] - (p3[1] - p1[1]) * t)
        d += ' C%.2f,%.2f %.2f,%.2f %.2f,%.2f' % (c1 + c2 + p2)
    return d

def linechart(pts, lo=80, hi=100, ticks=(80, 90, 100), labels=None, unit='%', last_label=None, color='#2746fb', aria=''):
    """Static line chart with gridlines, y labels, square points and a value flag on the last point."""
    n = len(pts)
    def y(p): return 100 - (p - lo) * 100.0 / (hi - lo)
    def x(i): return i * 100.0 / (n - 1)
    out = '<div class="cht" role="img" aria-label="' + aria + '">'
    for t in ticks:
        out += '<div class="gl" style="top:' + pct(y(t)) + '"><span>' + str(t) + unit + '</span></div>'
    line = smooth_path([(x(i), y(p)) for i, p in enumerate(pts)])
    area = line + ' L100,100 L0,100 Z'
    out += '<div class="pl"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="' + area + '" fill="' + color + '" opacity="0"/>' + LGRAD('lg' + str(abs(hash(aria)) % 9999), color) + '<path d="' + line + '" fill="none" stroke="#d6e0ff" stroke-width="6" vector-effect="non-scaling-stroke" stroke-linecap="round" opacity=".35" style="filter:blur(3px)"/><path d="' + line + '" fill="none" stroke="url(#lg' + str(abs(hash(aria)) % 9999) + ')" stroke-width="3" vector-effect="non-scaling-stroke" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 0 2px rgba(190,205,255,.55))"/></svg>'
    for i, p in enumerate(pts):
        out += ('<span class="pt" data-v="' + str(p) + unit + '"' + (' data-l="' + labels[i] + '"' if labels else '') + ' style="left:' + pct(x(i)) + ';top:' + pct(y(p)) + '"></span>')
    # the blue handle: starts on the last point, drag it (or use the arrow keys) to read every point
    out += ('<span class="pt last" tabindex="0" role="slider" aria-label="Drag along the chart to read each point" aria-valuemin="1" aria-valuemax="' + str(n) + '" aria-valuenow="' + str(n) + '" aria-valuetext="' + str(pts[-1]) + unit + '" style="left:' + pct(x(n - 1)) + ';top:' + pct(y(pts[-1])) + '"></span>'
            '<span class="vl" style="left:' + pct(x(n - 1)) + ';top:' + pct(y(pts[-1])) + '">' + (last_label or (str(pts[-1]) + unit)) + '</span>')
    out += '</div></div>'
    if labels:
        out += '<div class="xlb">' + ''.join('<span>' + l + '</span>' for l in labels) + '</div>'
    return out

def barchart(vals, labels, h=80, maxv=None, colors=None, show=None, aria=''):
    """Labelled bar chart: value above each bar, label below."""
    maxv = maxv or max(vals)
    out = '<div class="bars" style="height:' + str(h) + 'px" role="img" aria-label="' + aria + '">'
    for i, v in enumerate(vals):
        bh = max(2, round(v * (h - 34.0) / maxv))
        col = colors[i] if colors else '#2746fb'
        txt = show[i] if show else str(v)
        out += '<div><b>' + txt + '</b><i style="height:' + str(bh) + 'px;background:' + col + '"></i><span>' + labels[i] + '</span></div>'
    return out + '</div>'

def hbars(rows, warn=None, maxv=100, unit=''):
    """Horizontal bars: [(label, value)], red below warn."""
    out = ''
    for s, v in rows:
        bad = warn is not None and v < warn
        out += ('<div style="display:grid;grid-template-columns:128px minmax(0,1fr) 34px;gap:10px;align-items:center;height:26px"><span style="font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + s + '</span>'
                '<div class="bar' + (' r1' if bad else '') + '"><i style="width:' + pct(v * 100.0 / maxv) + '"></i></div><b style="font-size:13px;text-align:right;font-variant-numeric:tabular-nums' + (';color:#b3261e' if bad else '') + '">' + str(v) + unit + '</b></div>')
    return out

def empty(icon, title, text, action='', tone='t'):
    return '<div class="empty">' + ('<div class="ill" role="img" aria-label="Teacher pointing the way"></div>' if icon == 'ill' else sq(icon, tone + ' xl', 26)) + '<h3>' + title + '</h3><p>' + text + '</p>' + (('<div class="acts" style="margin-top:6px">' + action + '</div>') if action else '') + '</div>'

TOAST = '<sc-if value="{{toast}}" hint-placeholder-val="{{ false }}"><div class="toast" role="status"><i></i>{{toast}}</div></sc-if>'
TOAST_JS = "flash(m){ this.setState({toast:m}); clearTimeout(this._t); this._t=setTimeout(()=>this.setState({toast:''}),2600); }"

# ---------- data ----------
PUPILS = ['Adebayo Okonkwo','Chiamaka Eze','Fatima Abubakar','Tunde Ibrahim','Ngozi Obi','Emeka Nwankwo','Aisha Bello','Segun Adeyemi','Blessing Okafor','Yusuf Danjuma','Folake Adewale','Chidi Anyanwu','Zainab Musa','Ifeanyi Okoro','Temitope Balogun','Hauwa Garba','Obinna Eze','Kehinde Ogunleye','Amina Sani','David Udoh','Ebere Nnamdi','Musa Lawal','Funmilayo Ajayi','Uche Madu','Halima Suleiman','Ayodele Fashola']
# attendance this term per JSS 1A pupil (used by pupils list, class list, stats)
P_ATT = [98,93,84,95,96,93,88,86,94,97,99,93,90,95,92,96,94,91,98,90,85,92,97,95,93,96]
CLASSES = ['JSS 1A','JSS 1B','JSS 1C','JSS 2A','JSS 2B','JSS 2C','JSS 3A','JSS 3B','JSS 3C','SS 1A','SS 1B','SS 1C','SS 2A','SS 2B','SS 2C','SS 3A','SS 3B','SS 3C']
# 18 arms, 640 pupils. JSS 1A is 26, JSS 1C is 36.
SIZES = [26, 35, 36, 38, 34, 37, 36, 35, 38, 37, 36, 34, 38, 36, 35, 37, 36, 36]
assert sum(SIZES) == 640, sum(SIZES)
TEACHERS = [('Mrs Chioma Okonkwo','JSS 1A','English','Active'),('Mr Ibrahim Lawal','JSS 1B','Mathematics','Active'),('Miss Ngozi Okeke','JSS 1C','Basic Science','Away'),
 ('Mr Segun Adeyemi','JSS 2A','Civic Education','Active'),('Mrs Funke Balogun','JSS 2B','English','Active'),('Mr Chidi Anyanwu','JSS 2C','Mathematics','Active'),
 ('Mrs Zainab Musa','JSS 3A','Biology','Active'),('Mr Emeka Obi','JSS 3B','Physics','Active'),('Mrs Amaka Eze','JSS 3C','Chemistry','On leave'),
 ('Mr Tunde Bakare','SS 1A','Economics','Active'),('Mrs Hadiza Yusuf','SS 1B','Literature','Away'),('Mr Sunday Okafor','SS 1C','Geography','Active'),
 ('Mr Obinna Nwosu','SS 2A','Government','Active'),('Mrs Grace Effiong','SS 2B','Biology','Active'),('Mr Kunle Adebayo','SS 2C','Mathematics','Active'),
 ('Mrs Bisi Olatunji','SS 3A','English','Active'),('Mr Aliyu Garba','SS 3B','Physics','Active'),('Mrs Nkechi Umeh','SS 3C','Chemistry','Active')]
def initials(n):
    p = [w for w in n.split() if w not in ('Mr','Mrs','Miss','Dr')]
    return (p[0][0] + p[-1][0]).upper()
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

# ---- shadcn dropdown (Jojo 15/11) ----
DD_CK = '<svg class="ck" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
DD_CH = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 15l5 5 5-5M7 9l5-5 5 5"/></svg>'
def dropdown(key, label, heading, align='right', width=230, extra=''):
    """State names: dd_<key> open flag, <key>Val label, <key>Opts list of {n,t,cls,pick}, tog_<key> toggle."""
    side = 'right:0' if align == 'right' else 'left:0'
    return ('<div class="pop"><button type="button" class="sdd-t" onClick="{{tog_' + key + '}}" aria-haspopup="listbox" aria-label="Choose ' + label.lower() + '"><span style="color:#71717a">' + label + '</span><b style="font-weight:600">{{' + key + 'Val}}</b>' + DD_CH + '</button>'
            '<sc-if value="{{dd_' + key + '}}" hint-placeholder-val="{{ false }}"><div class="sdd-m" role="listbox" style="' + side + ';width:' + str(width) + 'px"><div class="sdd-l">' + heading + '</div>'
            '<sc-for list="{{' + key + 'Opts}}" as="o" hint-placeholder-count="4"><button type="button" class="{{o.cls}}" onClick="{{o.pick}}">' + DD_CK + '{{o.n}}<small>{{o.t}}</small></button></sc-for>' + extra + '</div></sc-if></div>')
# JS helper: this.ddv(key, items[[name,hint,disabled]], current, onPick) -> props
DD_JS = ("ddv(k,items,cur,pick){const o={};o['dd_'+k]=!!this.state['dd_'+k];o['tog_'+k]=()=>{const s={};['cls','subj','term'].forEach(x=>s['dd_'+x]=false);s['dd_'+k]=!this.state['dd_'+k];this.setState(s);};"
  "o[k+'Val']=items[cur][0];o[k+'Opts']=items.map((it,i)=>({n:it[0],t:it[1]||'',cls:'sdd-i'+(i===cur?' on':'')+(it[2]?' off':''),pick:()=>{if(it[2])return;const s={};s['dd_'+k]=false;this.setState(s);pick(i);}}));return o;}")
