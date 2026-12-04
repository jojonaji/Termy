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
def ic(k, s=18, sw=2):
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, min(sw, 1.9), I[k])
def sq(k, cls='', s=15):
    return '<span class="sq %s">%s</span>' % (cls, ic(k, s, 2.2))

ADMIN_NAV = [('g', 'TODAY'), ('AdminHome', 'School today', 'home', ''), ('Absent', 'Absent today', 'alert', '<span class="ct">31</span>'),
             ('g', 'SCHOOL'), ('Classes', 'Classes', 'class', '<span class="ct q">18</span>'), ('ATeachers', 'Teachers', 'users', '<span class="ct q">31</span>'), ('AStats', 'Statistics', 'chart', ''), ('History', 'History', 'clock', ''),
             ('g', 'SET UP'), ('Import', 'Import', 'import', ''), ('Setup', 'Setup', 'gear', ''), ('Help', 'Help', 'help', '')]
TEACH_NAV = [('g', 'TODAY'), ('TeacherHome', 'Today', 'home', ''), ('Attendance', 'Take register', 'check', ''),
             ('g', 'MY CLASS'), ('TPupils', 'Pupils', 'users', '<span class="ct q">26</span>'), ('TTimetable', 'Timetable', 'cal', ''), ('TStats', 'Class stats', 'chart', ''),
             ('g', 'MARKS'), ('TGrades', 'Grades', 'grade', ''), ('TReports', 'Report cards', 'card', ''), ('TExams', 'Exam papers', 'file', ''),
             ('g', ''), ('THelp', 'Help', 'help', '')]

def nav_html(role, active):
    items = ADMIN_NAV if role == 'admin' else TEACH_NAV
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
    else:
        chip, name, sub, ini, prof, notes, out, cls, n = '<span class="chip">CLASS CODE JSS1A7</span>', 'Mrs Chioma Okonkwo', 'Class teacher, JSS 1A', 'CO', 'TProfile', 'TNotes', 'SchoolCode', ' b', '3'
    home = 'AdminHome' if role == 'admin' else 'TeacherHome'
    return ('<div class="top"><div style="display:flex;align-items:center;gap:16px"><a href="' + home + '.dc.html" aria-label="Termy home" style="display:block"><img src="' + LOGO + '" alt="Termy" style="height:30px;width:auto;display:block"></a><span style="width:2px;height:26px;background:#d9e0f2"></span>'
            '<div style="display:flex;align-items:center;gap:10px">' + SCHOOL + '<span class="sch">Model College, Ikeja</span></div>'
            '<span class="chip line"><span class="dot"></span>FIRST TERM &middot; WEEK 9</span></div>'
            '<div style="display:flex;align-items:center;gap:12px">' + chip + '<a class="bell" href="' + notes + '.dc.html" aria-label="Notifications, ' + n + ' new">' + ic('bell', 16) + '<i>' + n + '</i></a>'
            '<span style="width:2px;height:26px;background:#d9e0f2"></span><div class="who"><b>' + name + '</b><span>' + sub + '</span></div>'
            '<a class="av' + cls + '" href="' + prof + '.dc.html" aria-label="Your profile">' + ini + '</a><a class="tl" href="' + out + '.dc.html">Sign out</a></div></div>')

def side_html(role, active):
    if role == 'admin':
        mini = '<div class="mini"><b>Teacher away?</b>Take over any class in two taps.<br><a class="tl" href="ATakeover.dc.html" style="color:#efbc2c">Cover a class &rarr;</a></div>'
    else:
        mini = '<div class="mini"><b>JSS 1A &middot; 26 pupils</b>Your class code is <span style="color:#efbc2c;font-weight:700">JSS1A7</span>.<br><a class="tl" href="TProfile.dc.html" style="color:#efbc2c">Your account &rarr;</a></div>'
    return '<nav class="side" aria-label="Main">%s<div class="sp"></div>%s</nav>' % (nav_html(role, active), mini)

HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>__TITLE__</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&amp;family=DM+Sans:wght@500;700;800&amp;family=Space+Grotesk:wght@500;600;700&amp;display=swap" rel="stylesheet">\n'
        '<style>__CSS__</style>\n</helmet>\n')
TAIL = '\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":1366,"height":768}}\'>\n__LOGIC__\n</script>\n</body>\n</html>\n'

def write(name, title, css, inner, logic):
    if not logic:
        logic = 'class Component extends DCLogic { renderVals(){ return {}; } }'
    inner = sentence_labels(inner)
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
        last = i == n - 1
        out += '<span class="pt' + (' last' if last else '') + '" style="left:' + pct(x(i)) + ';top:' + pct(y(p)) + '"></span>'
        if last:
            out += '<span class="vl" style="left:' + pct(x(i)) + ';top:' + pct(y(p)) + '">' + (last_label or (str(p) + unit)) + '</span>'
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
    return '<div class="empty">' + sq(icon, tone + ' xl', 26) + '<h3>' + title + '</h3><p>' + text + '</p>' + (('<div class="acts" style="margin-top:6px">' + action + '</div>') if action else '') + '</div>'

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
