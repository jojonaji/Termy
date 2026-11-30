import re
ACR = {'JSS','SS','CA','PDF','SMS','ID','OK','WAT','B','C','D','E','F','P','L','II','III','MCQ','PTA'}
PROPER={'Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday','January','February','March','April','May','June','July','August','September','October','November','December','Model','College','Ikeja','Termy','Excel','English','Yoruba','Igbo','Hausa','Nigeria','Nigerian','Whatsapp','Lagos','Mon','Tue','Wed','Thu','Fri','Sep','Oct','Nov','Dec'}
def _words(txt):
    v=set(PROPER)
    for m in re.finditer(r'\b(?:Mr|Mrs|Miss|Dr)\.? ([A-Z][a-z]+)(?: ([A-Z][a-z]+))?', txt):
        v.update(x for x in m.groups() if x)
    return v
def sentence(t, vocab):
    if '{{' in t:
        parts=re.split(r'(\{\{[^}]*\}\})', t); done=False; out=''
        for x in parts:
            if x.startswith('{{'): out+=x
            else:
                y=sentence(x, vocab) if not done else _lowerish(x, vocab)
                if re.search(r'[A-Za-z]', x): done=True
                out+=y
        return out
    return _sent(t, vocab)
def _lowerish(t, vocab):
    r=_sent('x '+t, vocab)
    return r[2:]
def _sent(t, vocab):
    bare=re.sub(r'&[a-z]+;','',t)
    if not re.search(r'[A-Z]{2,}', bare) or re.search(r'[a-z]', bare): return t
    out=[]; first=True
    for tok in re.split(r"(\s+|&[a-z]+;|[^\w&;'.]+)", t):
        if not tok or not re.search(r'[A-Za-z]', tok) or tok.startswith('&'):
            out.append(tok); continue
        w=tok
        if w in ACR or re.search(r'\d', w): out.append(w)
        elif first: out.append(w.capitalize())
        elif w.capitalize() in vocab: out.append(w.capitalize())
        else: out.append(w.lower())
        first=False
    return ''.join(out)
def sentence_labels(inner):
    vocab=_words(re.sub(r'<[^>]+>',' ',inner))
    fix=lambda m: m.group(1)+sentence(m.group(2),vocab)+'<'
    # simple labelled elements
    inner=re.sub(r'(<(?:div|span|label|b)\s+class="(?:lb|fl|ng)"[^>]*>)([^<]+)<', fix, inner)
    inner=re.sub(r'(<th[^>]*>)([^<]+)<', fix, inner)
    inner=re.sub(r'(<span\s+class="tag[^"]*"[^>]*>)([^<]+)<', fix, inner)
    # eyebrow and header rows: every text node inside
    def region(m):
        return re.sub(r'(>)([^<]+)<', fix, m.group(0))
    inner=re.sub(r'<div class="eb">.*?</div>', region, inner, flags=re.S)
    inner=re.sub(r'<div class="tr hdr"[^>]*>.*?</div>', region, inner, flags=re.S)
    return inner
PURE = r"""
/* ===== PURE shadcn content layer (Jojo 16/11: all app screens; keep blue/navy accents) ===== */
.c,.card{background:#fff}
.g>.c:not(.bl):not(.nv2),.g>a.c:not(.bl):not(.nv2),.card{border:1px solid var(--z2)!important;border-radius:12px;box-shadow:0 1px 2px rgba(0,0,0,.05)}
a.c:not(.bl):not(.nv2):hover,.c.hv:not(.bl):hover{background:#fafafa!important;color:var(--z9)}
a.c:not(.bl):not(.nv2):hover .lb,a.c:not(.bl):not(.nv2):hover .sub{color:var(--z5)!important}
.c.gr{background:#fafafa}
.lb{font-size:13px;font-weight:500;letter-spacing:0;color:var(--z5)}
.c.bl .lb,.c.nv2 .lb{color:rgba(255,255,255,.8)}
.sub{color:var(--z5)}
.c.bl .sub,.c.nv2 .sub{color:rgba(255,255,255,.82)}
h2.s{font-family:'Instrument Sans',system-ui,sans-serif;font-weight:600;font-size:16px;letter-spacing:-.01em}
.ch{height:48px}
.eb{font-size:14px;font-weight:400;letter-spacing:0;color:var(--z5)}
.eb a{color:var(--z5)}.eb a:hover{color:var(--z9)}
.eb i{color:#d4d4d8}
.btn{height:36px;padding:0 16px;border-radius:8px;background:#18181b;color:#fafafa;font-weight:500;box-shadow:0 1px 2px rgba(0,0,0,.05)}
.btn:hover{background:#27272a}
.btn.bk{background:#18181b}.btn.bk:hover{background:#27272a;color:#fafafa}
.btn.gh{background:#fff;color:var(--z9);box-shadow:inset 0 0 0 1px var(--z2),0 1px 2px rgba(0,0,0,.05)}
.btn.gh:hover{background:var(--z1)}
.btn.gh.dng{color:#dc2626;box-shadow:inset 0 0 0 1px var(--z2)}.btn.gh.dng:hover{background:#fef2f2;color:#dc2626}
.btn.y,.btn.gn{background:#18181b;color:#fafafa}.btn.y:hover,.btn.gn:hover{background:#27272a;color:#fafafa}
.btn.sm{height:32px;padding:0 12px}
.btn.lg{height:40px;padding:0 20px}
.btn[disabled]{background:#18181b;color:#fafafa;opacity:.5;box-shadow:none}
.btn.gh[disabled]{background:#fff;color:var(--z9)}
.c.bl .btn.gh.w,.c.nv2 .btn.gh.w,.btn.gh.w{background:transparent;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.6)}
.c.bl .btn:not(.gh),.c.nv2 .btn:not(.gh){background:#fff;color:var(--z9)}
.in{height:36px;border:1px solid var(--z2);border-radius:8px;font-size:14px;box-shadow:0 1px 2px rgba(0,0,0,.05)}
.in:hover{border-color:#d4d4d8}
.in:focus{border-color:#a1a1aa;box-shadow:0 0 0 3px rgba(161,161,170,.35)}
textarea.in{height:auto}
label.fl{font-size:14px;font-weight:500;letter-spacing:0;color:var(--z9)}
.tag{height:22px;padding:0 8px;border-radius:6px;font-size:12px;font-weight:500;border:1px solid transparent}
.t-g,.t-gs{background:#dcfce7;color:#166534}
.t-r,.t-rs{background:#fee2e2;color:#991b1b}
.t-y,.t-ys{background:#fef9c3;color:#854d0e}
.t-b{background:var(--z1);color:var(--z9)}
.t-n{background:#fff;color:var(--z9);border-color:var(--z2)}
.t-k{background:#18181b;color:#fafafa}
.chip:not(.line):not(.gold){background:var(--z1);color:var(--z9);letter-spacing:.02em}
.banner{border-radius:8px;font-size:14px}
.banner.ok{background:#f0fdf4;color:#166534;box-shadow:inset 0 0 0 1px #bbf7d0}
.banner.warn{background:#fefce8;color:#854d0e;box-shadow:inset 0 0 0 1px #fde68a}
.banner.err{background:#fef2f2;color:#991b1b;box-shadow:inset 0 0 0 1px #fecaca}
.banner.info{background:#fff;color:var(--z9);box-shadow:inset 0 0 0 1px var(--z2)}
.banner.ok .btn.gh.w{color:#166534;box-shadow:inset 0 0 0 1px #86efac}
.sm4>*,.cnt>div{background:#fff;border-color:var(--z2)!important}
.steps{background:var(--z1)}
.step{color:var(--z5)}.step.on{background:#fff;color:var(--z9);box-shadow:0 1px 3px rgba(0,0,0,.1)}.step.on i{background:#18181b;color:#fff}
.step.done i{background:#16a34a}
.tab b{background:#fff;color:var(--z9)}.tab.on b{background:var(--z1);color:var(--z9)}
.qc{border-color:var(--z2);background:#fff}
.mk{box-shadow:inset 0 0 0 1px var(--z2);border-radius:6px}
.mk:hover{box-shadow:inset 0 0 0 1px #a1a1aa;background:#fafafa}
.ib,.op,.ck{box-shadow:inset 0 0 0 1px var(--z2)}
.empty h3{font-family:'Instrument Sans',system-ui,sans-serif;font-weight:600;font-size:18px;letter-spacing:-.01em}
.empty p{color:var(--z5)}
.tl,a.tl{color:var(--z9);text-decoration:underline;text-underline-offset:4px;font-weight:500}a.tl:hover{color:#2746fb}
.g>.c.gr{border-radius:12px}
"""
PURE += r"""
.pl{border-bottom:1px solid var(--z1)!important;background:#fff!important;color:var(--z9)!important}
.pl:hover{background:#fafafa!important}
.pl.on{background:var(--z1)!important;color:var(--z9)!important;box-shadow:inset 3px 0 0 #2746fb}
.pl i{border-radius:50%}
.pd{border-radius:8px}
"""
