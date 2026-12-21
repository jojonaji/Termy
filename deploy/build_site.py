import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
"""Build a static, Vercel-ready Termy site.
/                 desktop marketing pages (live canvas boards); phones are sent to /m
/login ...        desktop sign-in screens, leading into the desktop web app
/web-app/<page>   desktop web app (all teacher + admin canvas screens); phones are sent to /app
/m                mobile marketing site
/app              mobile app demo; laptops are sent to the desktop web app
Round "Try the demo" button bottom-right on desktop and mobile marketing pages.
"""
import os, re, shutil, json
SC = ROOT + ''
SITE_SRC = SC + 'canvas/project/'   # website boards (synced with canvas V125)
APP_SRC = SC + 'canvas/project/'        # app + sign-in boards read live 17/11
OUT = SC + 'deploy/site/'
shutil.rmtree(OUT, ignore_errors=True)
for d in ('assets', 'm', 'app', 'web-app'): os.makedirs(OUT + d)

BLOBS = {
 '8c0ef6cd7510e58ba7dd5558fb55de16': ('logos/9aaaed5faad5b2e461e7fb4fb7126725.png', 'logo.png'),
 '6d4a64b026fc06581aea1c876fedf476': ('icon/6838b6ab92f12b1b79c240cf565f5185.png', 'mark.png'),
 'c102a803cbf1192bf3169c22a08c45e9': ('media/login-bg.mp4', 'login-bg.mp4'),
 '00623bd20d58ace68647afacdae1ab6c': ('media/login-poster.jpg', 'login-poster.jpg'),
 'b8953d524756ff0799908ba2f243d91c': ('media/classroom.jpg', 'classroom.jpg'),
 'ff1380bc58114f04e1026b5b1bddb1ca': ('media/girl.jpg', 'girl.jpg'),
}
for h, (src, dst) in BLOBS.items():
    shutil.copy(SC + src, OUT + 'assets/' + dst)

SITE = {'Landing': '/', 'Pricing': '/pricing', 'About': '/about', 'Team': '/team', 'Contact': '/contact'}
AUTH = {'Login': '/login', 'SchoolCode': '/class-code', 'Signup': '/signup', 'Forgot': '/forgot'}
# desktop app screen -> (web path, mobile app route)
APP = {
 'AdminHome': '/a/home', 'Classes': '/a/classes', 'AClass': '/a/class', 'ClassList': '/a/class', 'ATeachers': '/a/teachers',
 'ATeacher': '/a/teacher', 'AStats': '/a/stats', 'ATakeover': '/a/cover', 'Absent': '/a/absent', 'Export': '/a/export',
 'History': '/a/history', 'Import': '/a/import', 'Setup': '/a/setup', 'ANotes': '/a/notes', 'AProfile': '/profile',
 'Help': '/help', 'States': '/a/home', 'PupilProfile': '/t/pupil',
 'TeacherHome': '/t/home', 'Attendance': '/t/register', 'TGrades': '/t/grades', 'TExams': '/t/exams', 'TExamEditor': '/t/exam',
 'TExamPrint': '/t/print', 'TTimetable': '/t/timetable', 'TStats': '/t/stats', 'TPupils': '/t/pupils', 'TPupil': '/t/pupil',
 'TReports': '/t/reports', 'TReportCard': '/t/card', 'TNotes': '/t/notes', 'TProfile': '/profile', 'THelp': '/help', 'TImport': '/t/pupils',
 'AGoals': '/a/goals', 'AReportSettings': '/a/rcset', 'ABus': '/a/bus', 'ABusRoute': '/a/busone', 'AStore': '/a/store', 'AStoreItem': '/a/storeone', 'ParentPaid': '/p/home', 'PupilTestDone': '/s/test', 'AFees': '/a/fees', 'AFee': '/a/fee', 'AParents': '/a/parents', 'AAdmissions': '/a/adm', 'AStaffPay': '/a/staffpay', 'AStaffImport': '/a/staffimp', 'TFees': '/t/fees', 'TFee': '/t/fee', 'THomework': '/t/hw', 'ParentPage': '/p/home', 'TCbt': '/t/cbt', 'TCbtMark': '/t/cbtmark', 'PupilTest': '/s/test', 'AExpenses': '/a/exp', 'ACards': '/a/cards', 'AInsight': '/a/insightc', 'AInsightPupil': '/a/risk', 'NHome': '/n/home', 'NCampus': '/n/campus', 'NCompare': '/n/compare'}
def kebab(n): return re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '-', n).lower()
WEB = {n: '/web-app/' + kebab(n) for n in APP}
MOBILE = {'Landing': '/m', 'Pricing': '/m#pricing', 'About': '/m#about', 'Team': '/m#team', 'Contact': '/m#contact',
          'Login': '/app#/login', 'SchoolCode': '/app#/login', 'Signup': '/app#/signup', 'Forgot': '/app#/forgot'}
MOBILE.update({n: '/app#' + r for n, r in APP.items()})
TITLES = {'Landing': 'Termy: the school register, made simple', 'Pricing': 'Pricing | Termy', 'About': 'About | Termy',
          'Team': 'Team | Termy', 'Contact': 'Contact | Termy', 'Login': 'Admin sign in | Termy',
          'SchoolCode': 'Class teacher access | Termy', 'Signup': 'Create your school account | Termy', 'Forgot': 'Reset password | Termy'}

# engine: the local DC preview runtime, plus ref callbacks and focus keeping
REG = "<link rel=\"manifest\" href=\"/app/manifest.webmanifest\"><script>if(\"serviceWorker\" in navigator)addEventListener(\"load\",function(){navigator.serviceWorker.register(\"/sw.js\",{scope:\"/\"}).catch(function(){});});</script>"
GATE = '<script>' + open(SC + 'shared/gate.js').read() + '</script>'
FLUID = '<script>' + open(SC + 'shared/fluid.js').read() + '</script>'
ENG = open(SC + 'app/dcprev.js').read()
ENG = ENG[ENG.index('const ENGINE=`') + len('const ENGINE=`'):ENG.index('`;\n(async()')].replace('\\\\', '\\')
ENG = ENG.replace("[...ch.attributes].forEach(a=>{const mm=a.value.match(/^\\{\\{([^}]+)\\}\\}$/);",
  "[...ch.attributes].forEach(a=>{const mm=a.value.match(/^\\{\\{([^}]+)\\}\\}$/);if(a.name==='ref'){ch.removeAttribute('ref');if(mm){const f=get(scope,mm[1]);if(typeof f==='function')window.__refs.push([f,ch]);}return;}")
assert "a.name==='ref'" in ENG, 'ref patch failed'
ENG = ENG.replace("window.__render=function(){const vals=inst.renderVals();root.innerHTML=tpl;",
  "window.__refs=[];window.__render=function(){const ae=document.activeElement,fid=ae&&ae.id,ss=ae&&ae.selectionStart,se=ae&&ae.selectionEnd;window.__refs=[];const vals=inst.renderVals();root.innerHTML=tpl;")
ENG = ENG.replace("fix(r);walk(r,v);\n }", "fix(r);walk(r,v);window.__refs.forEach(p=>p[0](p[1]));\n }")
ENG = ENG.replace("const origWalk=walk;walkTop(root,vals);};",
  "walkTop(root,vals);if(fid){const el=document.getElementById(fid);if(el&&el!==document.activeElement){el.focus();try{el.setSelectionRange(ss,se);}catch(e){}}}};")
assert 'setSelectionRange' in ENG and '__refs.forEach' in ENG, 'engine patch failed'
# bound aria-pressed: write the real value (the preview runtime dropped it)
ENG = ENG.replace("if(a.name==='disabled'){if(v)ch.setAttribute('disabled','');else ch.removeAttribute('disabled');}return;}",
  "if(a.name==='disabled'){if(v)ch.setAttribute('disabled','');else ch.removeAttribute('disabled');}else{ch.setAttribute('aria-pressed',v?'true':'false');}return;}")
assert "setAttribute('aria-pressed'" in ENG, 'aria patch failed'

def link_fix(s):
    def rep(m):
        n = m.group(1); rest = m.group(2) or ''
        if n in SITE: return 'href="' + SITE[n] + rest + '"'
        if n in AUTH: return 'href="' + AUTH[n] + '"'
        if n in WEB: return 'href="' + WEB[n] + '"'
        return 'href="/login"'
    return re.sub(r'href="([A-Za-z]+)\.dc\.html(#[^"]*)?"', rep, s)

FAB_CSS = ('.demo-fab{position:fixed;right:max(20px,env(safe-area-inset-right));bottom:max(20px,env(safe-area-inset-bottom));z-index:9999;width:64px;height:64px;border-radius:50%;'
  'display:flex;align-items:center;justify-content:center;background:linear-gradient(160deg,#5b78ff,#2746fb);color:#fff;text-decoration:none;'
  'box-shadow:0 14px 30px -8px rgba(39,70,251,.7),inset 0 1px 0 rgba(255,255,255,.45);transition:transform .4s cubic-bezier(.16,1,.3,1)}'
  '.demo-fab::before{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid rgba(39,70,251,.45);animation:fabping 2.4s cubic-bezier(.16,1,.3,1) infinite}'
  '@keyframes fabping{0%{transform:scale(.85);opacity:1}100%{transform:scale(1.35);opacity:0}}'
  '.demo-fab:hover{transform:scale(1.06)}.demo-fab:active{transform:scale(.94)}'
  '.demo-fab:focus-visible{outline:3px solid #efbc2c;outline-offset:4px}'
  '.demo-fab .tip{position:absolute;right:76px;top:50%;transform:translate(6px,-50%);white-space:nowrap;background:#0d1330;color:#fff;font:600 14px "Instrument Sans",system-ui,sans-serif;padding:8px 12px;border-radius:10px;opacity:0;pointer-events:none;transition:opacity .3s,transform .3s}'
  '.demo-fab:hover .tip,.demo-fab:focus-visible .tip{opacity:1;transform:translate(0,-50%)}'
  '@media (prefers-reduced-motion:reduce){.demo-fab::before{animation:none;display:none}}')
FAB_SVG = ('<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 9.2v5.6l4.4-2.8z" fill="currentColor"/></svg>')
def fab(href): return '<a class="demo-fab" href="' + href + '" aria-label="Try the demo app">' + FAB_SVG + '<span class="tip">Try the demo app</span></a>'

def board(src, name, out, kind, title):
    s = open(src + name + '.dc.html').read()
    a, b = s.index('<helmet>'), s.index('</helmet>')
    head = s[a + 8:b]
    body = s[b + 9:s.index('</x-dc>')]
    sc = s[s.index('data-dc-script'):]
    script = sc[sc.index('>') + 1:sc.index('</script>')]
    for h, (_, dst) in BLOBS.items():
        head = head.replace('/_blob/' + h, '/assets/' + dst); body = body.replace('/_blob/' + h, '/assets/' + dst)
    body = link_fix(body)
    if kind == 'site':
        NAVK = '<div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:16px 40px'
        ni = body.find(NAVK)
        if ni >= 0:
            ne = body.index('>', ni)
            tag = body[ni:ne].replace('border-radius:12px', 'border-radius:0').replace('padding:16px 40px', 'padding:16px max(40px,4vw)')
            body = body[:ni] + tag + body[ne:]
        # let the main content column grow on very large screens
        body = body.replace('max-width:1312px', 'max-width:clamp(1312px,84vw,1880px)')
    assert '/_blob/' not in body + head, name + ' still has blob refs'
    if kind == 'site':
        fit = ('function fit(){var w=document.documentElement.clientWidth,r=document.getElementById("root");'
               'if(w<1366){r.style.width="1366px";r.style.zoom=w/1366;}else{r.style.width="";r.style.zoom="";}}')
        css = '<style>html{background:#f3f6fd}body{overflow-x:hidden}#root{width:100%;margin:0}' + FAB_CSS + '</style>'
        extra = fab('/login')
    else:  # fixed 1366x768 screen, scaled to fit the window and centred
        # full screen: scale to the window width, stretch the app to the window height (no frame, no rounded corners)
        fit = ('function fit(){var d=document.documentElement,z=Math.max(.5,Math.min(d.clientWidth/1366,1.6)),r=document.getElementById("root");'
               'r.style.zoom=z;r.style.height=Math.max(768,Math.floor(window.innerHeight/z))+"px";}')
        css = ('<style>html,body{margin:0;background:#f4f6fa}body{overflow-x:hidden}'
               '#root{width:1366px;height:768px;overflow:hidden;background:#f4f6fa}'
               '#root .app,#root>.pg,#root>.pg>div{width:100%!important;height:100%!important}</style>')
        extra = ''
        if kind == 'app' and name != 'TReportCard':
            # web-app screens fill the whole window on any monitor: scale up a little, then let the layout grow wider
            # (no 1366 box with grey around it)
            fit = ('function fit(){var d=document.documentElement,w=d.clientWidth,z=Math.max(.5,Math.min(w/1366,1.25)),r=document.getElementById("root");'
                   'r.style.zoom=z;r.style.width=Math.ceil(w/z)+"px";r.style.height=Math.max(768,Math.floor(window.innerHeight/z))+"px";}')
            css = ('<style>html,body{margin:0;background:#f3f6fd}body{overflow-x:hidden}'
                   '#root{overflow:hidden;background:#f3f6fd}'
                   '#root .app,#root>.pg,#root>.pg>div{width:100%!important;height:100%!important}</style>')
        if kind == 'app' and name == 'TReportCard':
            # two A4 pages side by side: scale to the window width, centred, page scrolls down; same colour to the edge
            fit = ('function fit(){var w=document.documentElement.clientWidth,z=Math.max(.3,Math.min(w/1736,1.25)),r=document.getElementById("root");'
                   'r.style.zoom=z;r.style.width=Math.ceil(w/z)+"px";}')
            css = ('<style>html,body{margin:0;background:#dfe3ee}body{overflow-x:hidden}'
                   '#root{height:auto;overflow:visible;background:#dfe3ee}#root iframe{margin:0 auto}</style>')
    if kind == 'auth' and name in ('Login', 'SchoolCode', 'Signup'):
        # sign-in screens fill the whole window on any monitor: picture about 58%, white form pane for the rest,
        # white all the way to the edge (no scaled 1366 box with grey around it), a little smaller than before
        import re as _re
        pat = _re.compile(r'<div style="((?:position:relative;)?)width:440px;flex:none;background:#fcfdff;box-sizing:border-box;padding:28px (?:56|72)px;')
        assert pat.search(body), name + ' form pane not found'
        body = pat.sub(lambda m: '<div class="authr" style="' + m.group(1) + 'width:42%;min-width:420px;flex:none;background:#fcfdff;box-sizing:border-box;padding:28px 48px;align-items:center;', body, count=1)
        fit = ('function fit(){var d=document.documentElement,w=d.clientWidth,z=Math.max(.75,Math.min(w/1366,1.25)),r=document.getElementById("root");'
               'r.style.zoom=z;r.style.width=Math.ceil(w/z)+"px";r.style.height=Math.floor(window.innerHeight/z)+"px";}')
        css = ('<style>html,body{margin:0;background:#fcfdff}body{overflow-x:hidden}'
               '#root{overflow:hidden;background:#fcfdff}#root>.pg,#root>.pg>div{width:100%!important;height:100%!important}'
               '#root .authr>*:not(.ill){width:100%;max-width:340px;box-sizing:border-box}</style>')
        extra = ''
    if kind == 'auth' and name == 'Forgot':
        # reset-password card: the grid background now runs to the edge of any monitor
        fit = ('function fit(){var d=document.documentElement,w=d.clientWidth,z=Math.max(.75,Math.min(w/1366,1.25)),r=document.getElementById("root");'
               'r.style.zoom=z;r.style.width=Math.ceil(w/z)+"px";r.style.height=Math.floor(window.innerHeight/z)+"px";}')
        css = ('<style>html,body{margin:0;background:#f3f6fd}body{overflow-x:hidden}'
               '#root{overflow:hidden;background:#f3f6fd}#root .app,#root>.pg,#root>.pg>div{width:100%!important;height:100%!important}</style>')
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>' + title + '</title>'
            '<meta name="description" content="Termy is the school register for Nigerian schools: attendance, grades and report cards in one place.">'
            '<link rel="icon" type="image/png" href="/favicon.png"><link rel="shortcut icon" href="/favicon.ico">'
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="Termy">' + GATE + REG +
            '<script>if(window.matchMedia&&matchMedia("(max-width:760px)").matches)location.replace(' + json.dumps(MOBILE[name]) + ');</script>'
            + head + css +
            '</head><body><div id="root"></div>' + extra +
            '<template id="tpl">' + body + '</template>'
            '<script>' + ENG + '</script>'
            '<script id="dcs" type="text/plain">' + script.replace('</', '<\\/') + '</script>'
            '<script>(function(){' + fit + 'fit();addEventListener("resize",fit);'
            'window.__boot(document.getElementById("tpl").innerHTML,document.getElementById("dcs").textContent.replace(/<\\\\\\//g,"</"));})();</script>'
            + FLUID + '</body></html>')
    fn = OUT + ('index.html' if out == '/' else out.strip('/') + '.html')
    open(fn, 'w').write(html)

for n, p in SITE.items(): board(SITE_SRC, n, p, 'site', TITLES[n])
for n, p in AUTH.items(): board(APP_SRC, n, p, 'auth', TITLES[n])
for n, p in WEB.items(): board(APP_SRC, n, p, 'app', 'Termy web app demo')

# mobile site: login goes into the mobile app demo, plus the round demo button
m = open(SC + 'mobile/index.html').read()
INJ = (FLUID + '<style>' + FAB_CSS + '.demo-fab .tip{display:none}</style>' + fab('/app') +
       '<script>(function(){var f=document.getElementById("lf");if(!f)return;f.addEventListener("submit",function(e){'
       'var code=document.getElementById("lcode"),t=code&&!code.hidden;'
       'if(t&&String(document.getElementById("l3").value).toUpperCase()!=="JSS1A7")return;'
       'e.preventDefault();e.stopImmediatePropagation();location.href="/app#/"+(t?"t":"a")+"/home";},true);})();</script>')
i = m.rindex('</body>') if '</body>' in m else len(m)
m = m[:i] + INJ + m[i:]
m = m.replace('<title>', '<link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="Termy">' + GATE + REG + '<title>', 1)
if '<meta name="viewport"' not in m:
    m = '<meta name="viewport" content="width=device-width,initial-scale=1">' + m
if not m.lstrip().lower().startswith('<!doctype'):
    m = '<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" type="image/png" href="/favicon.png"><link rel="shortcut icon" href="/favicon.ico"></head>' + m
open(OUT + 'm/index.html', 'w').write(m)

# mobile app demo: laptops and desktops go to the desktop web app instead
REV = {}
for n, r in APP.items(): REV.setdefault(r, WEB[n])
a = open(SC + 'mobileapp/index.html').read()
a = a.replace('<title>Termy app</title>', '<title>Termy app demo</title>', 1)
GO = ('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' + GATE +
      '<link rel="manifest" href="/app/manifest.webmanifest"><meta name="theme-color" content="#f4f6fa"><meta name="color-scheme" content="light"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Termy"><link rel="apple-touch-icon" href="/app/apple-touch-icon.png">'
      '<script>if("serviceWorker" in navigator)addEventListener("load",function(){navigator.serviceWorker.register("/sw.js",{scope:"/"}).catch(function(){});});</script>'
      '<script>(function(){if(!(window.matchMedia&&matchMedia("(min-width:900px)").matches&&screen.width>=900))return;'
      'var R=' + json.dumps(REV) + ',h=(location.hash||"").slice(1);'
      'location.replace(R[h]||(h.indexOf("/t/")===0?"/web-app/teacher-home":h.indexOf("/a/")===0?"/web-app/admin-home":"/login"));})();</script>')
a = '<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" type="image/png" href="/favicon.png"><link rel="shortcut icon" href="/favicon.ico">' + GO + '</head>' + a
open(OUT + 'app/index.html', 'w').write(a)
g = json.load(open(SC + 'shared/gate.json')); assert g.get('v') == 1
shutil.copy(SC + 'shared/gate.json', OUT + 'gate.json')
shutil.copy(SC + 'shared/locked.html', OUT + 'locked.html')
if os.path.exists(SC + 'hq/index.html'):  # Termy HQ (staff console): unlisted, never cached by the service worker
    os.makedirs(OUT + 'hq', exist_ok=True)
    shutil.copy(SC + 'hq/index.html', OUT + 'hq/index.html')
shutil.copy(SC + 'shared/pwa/apple-touch-icon.png', OUT + 'apple-touch-icon.png')
shutil.copy(SC + 'shared/pwa/favicon.png', OUT + 'favicon.png')
shutil.copy(SC + 'shared/404.html', OUT + '404.html')
shutil.copy(SC + 'shared/pwa/favicon.ico', OUT + 'favicon.ico')
shutil.copy(SC + 'shared/pwa/sw.js', OUT + 'sw.js')
shutil.copy(SC + 'shared/pwa/apple-touch-icon.png', OUT + 'apple-touch-icon-precomposed.png')
for f in os.listdir(SC + 'shared/pwa'):
    shutil.copy(SC + 'shared/pwa/' + f, OUT + 'app/' + f)

json.dump({'cleanUrls': True, 'trailingSlash': False,
           'redirects': [{'source': '/web-app', 'destination': '/login', 'permanent': False}],
           'headers': [{'source': '/assets/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=86400'}]}, {'source': '/(gate.json|hq|hq/(.*))', 'headers': [{'key': 'Cache-Control', 'value': 'no-store'}, {'key': 'X-Robots-Tag', 'value': 'noindex'}]}, {'source': '/(app/)?sw.js', 'headers': [{'key': 'Cache-Control', 'value': 'no-cache'}, {'key': 'Service-Worker-Allowed', 'value': '/'}]}]},
          open(OUT + 'vercel.json', 'w'), indent=2)
# Cloudflare Pages reads these instead of vercel.json (Vercel ignores them)
open(OUT + '.assetsignore', 'w').write('vercel.json\n')  # Cloudflare Workers: don't publish Vercel's config
open(OUT + '_redirects', 'w').write('/web-app /login 302\n')
open(OUT + '_headers', 'w').write('/assets/*\n  Cache-Control: public, max-age=86400\n/sw.js\n  Cache-Control: no-cache\n  Service-Worker-Allowed: /\n/app/sw.js\n  Cache-Control: no-cache\n  Service-Worker-Allowed: /\n/gate.json\n  Cache-Control: no-store\n/hq\n  Cache-Control: no-store\n  X-Robots-Tag: noindex\n/hq/*\n  Cache-Control: no-store\n  X-Robots-Tag: noindex\n')
open(OUT + 'robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
print(len(WEB), 'web-app screens;', sorted(os.listdir(OUT)))
