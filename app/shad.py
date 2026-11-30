# shadcn-shape layer: Termy colours, shadcn geometry (radius, 1px soft borders, shadow-sm, ring focus)
SHAD = r"""
/* ===== shadcn shape layer ===== */
:root{--rd:10px;--rs:8px;--bd:#e3e8f4;--sh:0 1px 2px rgba(13,19,48,.06),0 1px 3px rgba(13,19,48,.05);--ring:0 0 0 3px rgba(39,70,251,.28)}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:none;box-shadow:var(--ring)}
.top{border-bottom:1px solid var(--bd)}
.side{border-right:1px solid var(--bd);padding:12px 12px 12px}
a.nv{border-radius:var(--rs);height:36px}
a.nv .ct{border-radius:999px}
.mini{border-radius:var(--rd)}
.chip{border-radius:999px;height:26px}
.chip .dot{border-radius:50%}
.av{border-radius:50%}
.bell{border-radius:var(--rs);border:1px solid var(--bd);box-shadow:var(--sh)}
.bell i{border-radius:999px}
.btn{border-radius:var(--rs);box-shadow:var(--sh)}
.btn.gh{box-shadow:inset 0 0 0 1px #c9d2e8,var(--sh)}
.btn.gh.dng{box-shadow:inset 0 0 0 1px #b3261e}
.btn.gh.w{box-shadow:inset 0 0 0 1px rgba(255,255,255,.7)}
.btn.lg{border-radius:var(--rd)}
.g{gap:10px;background:transparent;border:0}
.g>.c,.g>a.c,.g>div{border:1px solid var(--bd);border-radius:var(--rd);box-shadow:var(--sh)}
.g>.c.bl,.g>.c.nv2{border-color:transparent}
.card{border:1px solid var(--bd);border-radius:var(--rd);box-shadow:var(--sh);overflow:hidden}
.ch{border-bottom:1px solid var(--bd)}
th{border-bottom:1px solid var(--bd)}
td{border-bottom:1px solid #eef1f8}
.tag{border-radius:6px;height:22px;font-weight:600;padding:0 8px}
.bar{border-radius:999px}.bar i{border-radius:999px}
.in{border:1px solid #d3daea;border-radius:var(--rs);box-shadow:var(--sh)}
.in:hover{border-color:#aab3c8}
.in:focus{border-color:#2746fb;box-shadow:var(--ring)}
.tabs{display:inline-flex;gap:2px;background:#e9edf7;padding:3px;border-radius:var(--rd);width:max-content}
.tab{border:0;margin:0;height:32px;border-radius:7px;background:transparent;color:#5b6670}
.tab:hover{background:rgba(255,255,255,.6);color:#0d1330}
.tab.on{background:#fff;color:#0d1330;box-shadow:0 1px 3px rgba(13,19,48,.12)}
.tab b{border-radius:999px}.tab.on b{background:#e9edff;color:#2746fb}
.banner{border-radius:var(--rd)}
.banner.warn{box-shadow:inset 0 0 0 1px #efbc2c}.banner.err{box-shadow:inset 0 0 0 1px #b3261e}
.toast{border-radius:var(--rd);box-shadow:0 10px 30px rgba(13,19,48,.25)}
.toast i{border-radius:50%}
.dlg{border-radius:14px;border-top:0;box-shadow:0 24px 60px rgba(13,19,48,.35);position:relative;overflow:hidden}
.dlg::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:#2746fb}
.sw{border-radius:999px}.sw::after{border-radius:50%}
.sk{border-radius:6px}
.steps{gap:4px;background:#e9edf7;border:0;padding:4px;border-radius:var(--rd)}
.step{border-radius:7px;background:transparent}
.step.on{background:#2746fb}.step.done{background:#fff}
.step i{border-radius:50%}
.tr.hdr{border-bottom:1px solid var(--bd)}
.tr{border-bottom:1px solid #eef1f8}
.cht .pt{border-radius:50%}
.cht .vl{border-radius:6px}
.bars i{border-radius:5px 5px 0 0}
.lgd i{border-radius:3px}
.scr::-webkit-scrollbar-thumb{border-radius:999px}
"""
SHAD += r"""
/* per-screen pieces */
.cnt{gap:6px;background:transparent;border:0}
.cnt>div{border:1px solid var(--bd);border-top:4px solid #0a7a4b;border-radius:var(--rs);box-shadow:var(--sh)}
.rg{column-gap:1px}
.mk{border-radius:6px;box-shadow:inset 0 0 0 1px #d3daea}
.mk:hover{box-shadow:inset 0 0 0 1px #0d1330}
.mk.oP,.mk.oA,.mk.oL{box-shadow:var(--sh)}
.sc{border:1px solid #d3daea;border-radius:6px}
.sm4{gap:6px;background:transparent;border:0}
.sm4>*{border:1px solid var(--bd);border-radius:var(--rs)}
.qc{border:1px solid var(--bd);border-left:4px solid #2746fb;border-radius:var(--rd);box-shadow:var(--sh)}
.ib{border-radius:var(--rs);box-shadow:inset 0 0 0 1px #d3daea}
.op{border-radius:var(--rs);box-shadow:inset 0 0 0 1px #d3daea;overflow:hidden}
.op.ok{box-shadow:inset 0 0 0 1px #0a7a4b}
.mix{gap:3px}.mix>*{border-radius:999px}
.ck{border-radius:var(--rs);box-shadow:inset 0 0 0 1px #d3daea}
.ck.u::after{border-radius:50%}
.cal,.pc{gap:4px;background:transparent}
.pd{border-radius:6px;border:1px solid #eef1f8}
.pd.t{box-shadow:inset 0 0 0 1px #2746fb}
.hm{border-radius:var(--rs)}
.g:has(>.hm){gap:4px;padding:4px}
.g>.hm{box-shadow:none;border:0}
"""
SHAD += r"""
/* icons without bounding boxes (Jojo 15/11) */
.sq,.sq.t,.sq.w,.sq.gd,.sq.n,.sq.gr,.sq.rd{background:none!important;box-shadow:none!important;color:#2746fb;width:auto;min-width:20px}
.sq.gd{color:#b88a00}.sq.n{color:#0d1330}.sq.gr{color:#0a7a4b}.sq.rd{color:#b3261e}
.sq.lg,.sq.xl{width:auto;height:auto}
.sq.lg svg{width:26px;height:26px}.sq.xl svg{width:36px;height:36px}
a.nv .sq{color:#2746fb}
a.nv:hover .sq{background:none!important;color:#0d1330}
a.nv.on .sq{background:none!important;color:#fff}
.c.bl .sq,.c.nv2 .sq,.mini .sq,.banner.ok .sq{color:#fff}
a.c.bl:hover .sq,a.c.nv2:hover .sq,a.c:hover .sq{color:#0d1330}
"""
SHAD += r"""
/* term chip: blue outline (Jojo 15/11) */
.chip.line{background:#fcfdff;color:#2746fb;box-shadow:inset 0 0 0 1.5px #2746fb}
"""
SHAD += r"""
/* ===== pure shadcn: tables, toasts, dialogs, dropdowns, date picker (Jojo 15/11) ===== */
:root{--z9:#09090b;--z5:#71717a;--z2:#e4e4e7;--z1:#f4f4f5}
th,.tr.hdr{background:#fff;color:var(--z5);font-size:13px;font-weight:500;letter-spacing:0;text-transform:none;border-bottom:1px solid var(--z2)}
td,.tr{border-bottom:1px solid var(--z1)}
tr.r:hover,.tr:not(.hdr):hover{background:var(--z1)}
.toast{background:#fff;color:var(--z9);border:1px solid var(--z2);border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.08);font-weight:500;padding:12px 16px}
.toast i{width:16px;height:16px;border-radius:50%;background:#16a34a;box-shadow:inset 0 0 0 4px #dcfce7}
.scrim{background:rgba(0,0,0,.5)}
.dlg{border-radius:10px;border:1px solid var(--z2);box-shadow:0 10px 15px -3px rgba(0,0,0,.1),0 4px 6px -4px rgba(0,0,0,.1);padding:24px;background:#fff}
.dlg::before{display:none}
.dlg h2,.dlg h2.s{font-family:inherit;font-weight:600;font-size:18px;letter-spacing:-.01em;color:var(--z9)}
.dlg .sub{color:var(--z5);font-size:14px;line-height:20px}
.dlg .in{border-color:var(--z2);border-radius:8px}
.dlg label.fl{font-size:14px;font-weight:500;letter-spacing:0;color:var(--z9)}
.pop{position:relative;display:inline-flex}
.sdd-t{height:40px;padding:0 12px 0 14px;border:1px solid var(--z2);border-radius:8px;background:#fff;color:var(--z9);font-size:14px;font-weight:500;display:inline-flex;align-items:center;gap:10px;box-shadow:0 1px 2px rgba(0,0,0,.05);cursor:pointer}
.sdd-t:hover{background:var(--z1)}
.sdd-t svg{color:var(--z5)}
.sdd-m{position:absolute;top:calc(100% + 6px);right:0;z-index:40;width:230px;background:#fff;border:1px solid var(--z2);border-radius:8px;padding:4px;box-shadow:0 4px 6px -1px rgba(0,0,0,.1),0 2px 4px -2px rgba(0,0,0,.1);animation:pin .18s ease-out both;color:var(--z9)}
.sdd-l{font-size:12px;font-weight:500;color:var(--z5);padding:6px 8px 4px}
.sdd-s{height:1px;background:var(--z2);margin:4px -4px}
.sdd-i{display:flex;align-items:center;gap:8px;width:100%;height:32px;padding:0 8px 0 30px;border:0;border-radius:6px;background:none;font-size:14px;color:var(--z9);text-align:left;position:relative;cursor:pointer}
.sdd-i:hover{background:var(--z1)}
.sdd-i .ck{position:absolute;left:9px;top:9px;display:none}
.sdd-i.on .ck{display:block}
.sdd-i small{margin-left:auto;color:var(--z5);font-size:12px}
.dp-t{background:none;border:0;padding:4px 8px;border-radius:6px;display:inline-flex;align-items:center;gap:8px;cursor:pointer;color:#0d1330}
.dp-t:hover{background:var(--z1)}
.dp-t h2{white-space:nowrap}
.dp{position:absolute;top:calc(100% + 6px);left:50%;transform:translateX(-50%);z-index:40;width:280px;background:#fff;border:1px solid var(--z2);border-radius:10px;padding:12px;box-shadow:0 4px 6px -1px rgba(0,0,0,.1),0 2px 4px -2px rgba(0,0,0,.1);animation:pin .18s ease-out both;color:var(--z9);font-family:inherit}
.dp-h{display:flex;align-items:center;justify-content:space-between;font-size:14px;font-weight:500;margin-bottom:8px}
.dp-n{width:28px;height:28px;border:1px solid var(--z2);border-radius:6px;background:#fff;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;color:var(--z9);padding:0}
.dp-n:hover{background:var(--z1)}.dp-n[disabled]{opacity:.4;cursor:default}
.dp-g{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center}
.dp-w{font-size:12px;color:var(--z5);height:26px;line-height:26px}
.dp-d{height:34px;border:0;border-radius:6px;background:none;font-size:13px;color:var(--z9);cursor:pointer;padding:0}
.dp-d:hover{background:var(--z1)}
.dp-d.mu{color:#a1a1aa;cursor:default}.dp-d.mu:hover{background:none}
.dp-d.td{background:var(--z1);font-weight:600}
.dp-d.on{background:#18181b;color:#fafafa}
.dp-f{display:flex;justify-content:space-between;align-items:center;margin-top:8px;padding-top:8px;border-top:1px solid var(--z2);font-size:12px;color:var(--z5)}
.dy.pick{box-shadow:inset 0 0 0 2px #18181b!important}
@keyframes pin{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
.dp{animation-name:pinc}@keyframes pinc{from{opacity:0;transform:translate(-50%,-4px)}to{opacity:1;transform:translate(-50%,0)}}
"""
SHAD += r"""
.dlg .btn{height:36px;border-radius:8px;background:#18181b;color:#fafafa;box-shadow:0 1px 2px rgba(0,0,0,.05);font-weight:500}
.dlg .btn:hover{background:#27272a}
.dlg .btn.gh{background:#fff;color:var(--z9);box-shadow:inset 0 0 0 1px var(--z2)}
.dlg .btn.gh:hover{background:var(--z1)}
.dlg .btn[disabled]{background:#18181b;color:#fafafa;opacity:.5}
.dlg .lb{font-size:14px;font-weight:500;letter-spacing:0;color:var(--z9)}
"""
SHAD += r"""
.dlg h1,.dlg h2,.dlg h3,.dlg .big{font-family:'Instrument Sans',system-ui,sans-serif!important;font-weight:600!important;font-size:19px!important;line-height:26px!important;letter-spacing:-.01em!important;color:var(--z9)}
"""
SHAD += r"""
.sdd-i.off{color:#a1a1aa;cursor:not-allowed}.sdd-i.off:hover{background:none}
.ddrow{display:flex;gap:8px;align-items:center}
"""
SHAD += r"""
/* shadcn Card (login-04 style) */
.scard{background:#fff;border:1px solid var(--z2);border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.08),0 10px 30px -12px rgba(13,19,48,.18);padding:28px;display:flex;flex-direction:column;gap:18px;color:var(--z9);font-family:'Instrument Sans',system-ui,sans-serif}
.scard img{height:26px;width:auto;align-self:flex-start}
.sc-h{display:flex;flex-direction:column;gap:6px}
.sc-t{font-size:24px;font-weight:600;letter-spacing:-.02em;line-height:30px}
.sc-d{font-size:14px;line-height:20px;color:var(--z5)}
.sc-f{display:flex;flex-direction:column;gap:8px}
.sc-l{font-size:14px;font-weight:500}
.sc-in{height:40px;border:1px solid var(--z2);border-radius:8px;padding:0 12px;font-size:14px;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.05);font-family:inherit;color:var(--z9);width:100%}
.sc-in:focus{outline:none;border-color:#a1a1aa;box-shadow:0 0 0 3px rgba(161,161,170,.35)}
.sc-b{height:40px;border:0;border-radius:8px;background:#18181b;color:#fafafa;font-size:14px;font-weight:500;display:flex;align-items:center;justify-content:center;text-decoration:none;cursor:pointer;font-family:inherit;width:100%}
.sc-b:hover{background:#27272a}
.sc-b[disabled]{opacity:.5;cursor:not-allowed}
.sc-b.o{background:#fff;color:var(--z9);box-shadow:inset 0 0 0 1px var(--z2)}.sc-b.o:hover{background:var(--z1)}
.sc-ft{display:flex;justify-content:space-between;border-top:1px solid var(--z2);padding-top:16px;font-size:14px}
.sc-ft a{color:var(--z9);text-decoration:underline;text-underline-offset:4px}
.sc-ft a:hover{color:#2746fb}
"""
SHAD += r"""
.sc-row{display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid var(--z1)}
.sc-rt{font-size:14px;font-weight:500;color:var(--z9)}
.sc-sep{height:1px;background:var(--z2)}
.sc-av{width:52px;height:52px;border-radius:50%;background:var(--z1);color:var(--z9);display:flex;align-items:center;justify-content:center;font-weight:600;font-size:17px;flex:none}
.sc-av.b{background:#2746fb;color:#fff}
.sc-badge{display:inline-flex;align-items:center;height:22px;padding:0 8px;border-radius:6px;border:1px solid var(--z2);font-size:12px;font-weight:500;color:var(--z9);background:#fff}
.sc-kbd{font-family:ui-monospace,Menlo,monospace;font-size:12px;background:var(--z1);border:1px solid var(--z2);border-radius:4px;padding:1px 6px;margin-left:4px}
.sc-b.sm{height:32px;width:auto;padding:0 12px;font-size:13px}
.sc-b.dng{color:#dc2626}.sc-b.dng:hover{background:#fef2f2}
.sc-sw{width:36px;height:20px;border-radius:999px;border:0;background:var(--z2);position:relative;padding:0;flex:none;cursor:pointer;transition:background .2s}
.sc-sw i{position:absolute;left:2px;top:2px;width:16px;height:16px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2);transition:transform .2s}
.sc-sw.on{background:#18181b}.sc-sw.on i{transform:translateX(16px)}
"""
