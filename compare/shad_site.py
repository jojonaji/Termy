import re,sys,os
D=sys.argv[1]; files=sys.argv[2:]
LAYER='''
/* ===== shadcn shape layer (Termy colours) ===== */
.bn,.bw,.glass,.glass-sm,.cc2,.tc,.cmp,.ctr,.strip,.mstat{border-radius:14px}
.bn,.bw{box-shadow:0 1px 2px rgba(13,19,48,.06),0 1px 3px rgba(13,19,48,.05)}
.chip,.bn .chip{border-radius:999px}
a.btn,a.bk,.bk,a.btn-blue{border-radius:10px!important}
input,textarea,select,.gin{border-radius:10px!important;border-width:1px!important}
input:focus,.gin:focus,textarea:focus{outline:none!important;box-shadow:0 0 0 3px rgba(39,70,251,.28)!important;border-color:#2746fb!important}
.faq{border:1px solid #e3e8f4;border-radius:12px;overflow:hidden;margin-bottom:10px}
.faq .pl{border-radius:8px}
.rng{border-radius:999px}
'''
BGS=('#fcfdff','#fff;','#ffffff','#2746fb','#0d1330','#efbc2c','rgba(255,255,255','#e9edff','#eefaf4','#fff4cf')
def fix_style(m):
    s=m.group(1)
    if 'gap:2px' in s and '#d9e0f2' in s:
        s=s.replace('gap:2px','gap:16px').replace('background:#d9e0f2','background:transparent').replace('padding:2px','padding:0').replace('border:2px solid #d9e0f2','border:0')
    s=re.sub(r'border-radius:0(?=[;"]|$)','border-radius:10px',s)
    s=s.replace('1.5px solid','1px solid')
    if 'border-radius' not in s and 'padding' in s and any(b in s for b in BGS):
        big = re.search(r'(^|;)\s*width:(1[0-9]{3}|[2-9][0-9]{3})px',s) or 'width:100%' in s or 'max-width' in s or 'position:absolute;left:0;top:0;right:0;bottom:0' in s or re.search(r'padding:\s*(9\d|1\d\d)px',s)
        if not big:
            s=s.rstrip(';')+';border-radius:12px'
    return 'style="'+s+'"'
for f in files:
    p=os.path.join(D,f); t=open(p).read()
    if 'shadcn shape layer' in t: print('skip',f); continue
    h1=t.index('<helmet>'); h2=t.index('</helmet>')
    head=t[h1:h2]; i=head.rindex('</style>')
    head=head[:i].replace('border-radius:0;','border-radius:12px;')+LAYER+head[i:]
    body=t[h2:]
    sc=body.index('<script type="text/x-dc"')
    b=re.sub(r'style="([^"]*)"',fix_style,body[:sc])
    t=t[:h1]+head+b+body[sc:]
    open(p,'w').write(t); print('ok',f)
