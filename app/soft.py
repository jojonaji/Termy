"""SOFT layer for the desktop web app: brings the approved mobile soft look (Jojo's canvas comments, 17/11)
to the 1366x768 boards. Appended after SHAD and PURE in base.write(), so it wins on equal specificity."""

SOFT = """
/* ===== SOFT layer (desktop port of the mobile redesign, 30/11) ===== */
:root{--z5:#5f6577;--ink:#16181f;--pb:#c9d6fd;--pb2:#dfe8fe;--py:#fbf1c7}
/* flat ground, white chrome */
body,.app{background:#f4f6fa}
.main{background:#f4f6fa}
.top{background:#fff;border-bottom:1px solid #eceef4}
.side{background:#fff;border-right:1px solid #eceef4}
/* bell: no circle, no border */
.bell{border:0!important;box-shadow:none!important;background:transparent!important}
.bell:hover{background:#f4f6fa!important}
/* cards: white, round, no border, no shadow */
.c,.card,.scard{border-radius:20px}
.g>.c:not(.bl):not(.nv2),.g>a.c:not(.bl):not(.nv2),.card,.scard{border:0!important;box-shadow:none!important;background:#fff}
.g{gap:12px}
/* KPI tiles: pastels, one bold blue or dark tile per row */
.g>.c.k:not(.bl):not(.nv2):nth-child(3n+1){background:var(--pb2)!important}
.g>.c.k:not(.bl):not(.nv2):nth-child(3n+2){background:var(--py)!important}
.g>.c.k:not(.bl):not(.nv2):nth-child(3n){background:var(--pb)!important}
.g>.c.k:not(.bl):not(.nv2) .lb{color:#3d4256!important}
.g>.c.k:not(.bl):not(.nv2) .sub{color:#454b5c!important}
a.c.k:not(.bl):not(.nv2):hover{filter:brightness(.97)}
.c.bl{background:linear-gradient(160deg,#4a68ff,#2746fb 60%)}
.c.nv2{background:var(--ink)}
.g>.c.bl,.g>.c.nv2{box-shadow:0 6px 14px -10px rgba(39,70,251,.45)!important;border:0!important}
.g>.c.nv2{box-shadow:0 6px 14px -10px rgba(13,19,48,.45)!important}
/* icons: never boxed; colour by meaning */
.sq.gd{color:#8a6300}
.sq.gr{color:#0a7a4b!important}
.sq.rd{color:#b3261e!important}
.sq.n{color:var(--ink)!important}
.c.bl .sq,.c.bl .kt svg{color:#fff!important}
.c.nv2 .sq,.c.nv2 .kt svg{color:#efbc2c!important}
/* buttons and tabs: pills */
.btn{border-radius:999px!important}
.btn,.btn.bk,.btn.y,.btn.gn{background:var(--ink)}
.c.bl .btn:not(.gh),.c.nv2 .btn:not(.gh){background:#fff;color:var(--ink)}
.tabs{background:transparent!important;gap:6px!important;padding:0!important}
.tab{border-radius:999px!important;border:1px solid #e2e5ee!important;background:#fff!important;color:var(--ink)!important;box-shadow:none!important;height:34px}
.tab.on{background:var(--ink)!important;color:#fff!important;border-color:var(--ink)!important}
.tab.on b{background:rgba(255,255,255,.18)!important;color:#fff!important}
.tag{border-radius:999px}
/* inputs */
input.in,.in,select.in,textarea.in{border-radius:12px}
/* admin class grid: light tints, not solid red */
.hm{border:1px solid #dbe4ff;border-radius:12px!important;background:#eef3ff}
.hm.u{background:#fef1f0!important;color:var(--ink)!important;border-color:#f8cfcb}
.hm.u span{color:#b3261e!important}
.hm.w{background:#fff8e6!important;border-color:#f6e2a8}
.hm.w span{color:#8a6300!important}
/* calendars: square cells, no gaps, thin lines in each cell's shade (Jojo 14/12; must win over the layers before this one) */
.cal,.pc{background:#fff!important;gap:0!important;border-top:1px solid #d3d9e6;border-left:1px solid #d3d9e6}
.dy,.pd{border-radius:0!important;border:0!important;border-right:1px solid #d3d9e6!important;border-bottom:1px solid #d3d9e6!important;box-shadow:none!important;background:#fff}
.dy.f{background:#ecfdf3;border-right-color:#a9dfc2!important;border-bottom-color:#a9dfc2!important}
.dy.b{background:#fff8e6;border-right-color:#ecd48a!important;border-bottom-color:#ecd48a!important}
.dy.a{background:#fef1f0;border-right-color:#f2b3ad!important;border-bottom-color:#f2b3ad!important}
.dy.t,.pd.t{background:var(--ink)!important;color:#fff!important}
.dy.t .d,.dy.t .s,.dy.t .v small{color:#fff!important}
.dy.o,.dy.h,.dy.x,.pd.o{background:#f4f4f5;color:#71717a}
.pd.P{background:#ecfdf3;border-right-color:#a9dfc2!important;border-bottom-color:#a9dfc2!important}.pd.P b{background:none!important;color:#0a7a4b!important}
.pd.A{background:#fef1f0;border-right-color:#f2b3ad!important;border-bottom-color:#f2b3ad!important}.pd.A b{background:none!important;color:#b3261e!important}
.pd.L{background:#fff8e6;border-right-color:#ecd48a!important;border-bottom-color:#ecd48a!important}.pd.L b{background:none!important;color:#8a6300!important}
/* avatars stay round */
.av{border-radius:50%;flex:none;aspect-ratio:1/1}
/* Teacher home quick links: no strip background, own hover colour (comments 30/11) */
.qstrip{background:transparent!important}
.qstrip a.c.qa{border-radius:16px;background:#fff!important;transition:background .35s cubic-bezier(.16,1,.3,1),transform .35s cubic-bezier(.16,1,.3,1)}
.qstrip a.c.qa:hover{background:#efbc2c!important;transform:translateY(-1px)}
.qstrip a.c.qa:hover b,.qstrip a.c.qa:hover .sub,.qstrip a.c.qa:hover .sq{color:#0d1330!important}
/* admin class tiles: shorter, smaller type, Apple-calm (Jojo 04/12) */
.hm{padding:7px 9px!important;border-radius:12px!important;justify-content:space-between}
.hm b{font:600 12px/14px 'Instrument Sans',system-ui,sans-serif!important;letter-spacing:0}
.hm span{font:600 13px/15px 'Instrument Sans',system-ui,sans-serif!important;letter-spacing:0!important}
.hm.u span{font-size:11px!important}
/* smaller button text (Jojo 04/12) */
.btn{font-size:13px!important}
.btn.sm{font-size:12px!important;padding:0 12px}
.btn.lg{font-size:14px!important}
/* NO SHADOWS on cards and buttons (Jojo 14/12). Focus rings and inset hairlines stay; hover may lift. */
:root{--sh:0 0 0 0 transparent}
.btn:not(.gh),.bell,.g>.c,.g>a.c,.g>div,.card,.cnt>div,.mk.oP,.mk.oA,.mk.oL,.qc,.scard,.sc-in,.tab.on,.step.on,.sdd-t,.dlg .btn:not(.gh),.g>.c.bl,.g>.c.nv2,.sq,.sq.w,.sq.gd,.sq.n,.sq.gr,.sq.rd,a.nv.on .sq,.glass,.in,.hm,.c{box-shadow:none!important}
.btn.gh{box-shadow:inset 0 0 0 1px #e4e4e7!important}.btn.gh.w{box-shadow:inset 0 0 0 1px rgba(255,255,255,.7)!important}.btn.gh.dng{box-shadow:inset 0 0 0 1px #b3261e!important}
/* NO SHADOWS, overlays and marketing included (Jojo 14/12). Hover may lift. */
.toast,.dlg,.sdd-m,.dp,.sc-sw i,.sw::after,.ttg,.sb,.si,.ss,.sm,.stt.on,.sdl,.sto,.scal,.cc,.glass-sm,.glass.rv,form.glass,.bn:not(:hover),.bw:not(:hover),a.btn-blue:not(:hover),a.gbtn:not(:hover),.cht .pt{box-shadow:none!important}
.card:has(.pc),.card:has(.cal){border-radius:0!important}
/* unread markers: round dots */
.dot{border-radius:50%}
/* nico icons: solid set, real cut-outs */
svg.nico{fill:currentColor!important;stroke:none!important;fill-opacity:1!important}
"""
