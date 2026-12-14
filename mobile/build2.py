import sys, base64, io
sys.path.insert(0,'pages')
import contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from teams import portrait, PEOPLE
from PIL import Image
def b64img(path, w, fmt='PNG', q=82):
    im=Image.open(path); im=im.convert('RGBA' if fmt=='PNG' else 'RGB')
    h=round(im.size[1]*w/im.size[0]); im=im.resize((w,h),Image.LANCZOS)
    buf=io.BytesIO(); im.save(buf,fmt,**({'quality':q,'optimize':True} if fmt=='JPEG' else {'optimize':True}))
    return 'data:image/%s;base64,%s'%(fmt.lower().replace('jpeg','jpeg'),base64.b64encode(buf.getvalue()).decode())
LOGO=b64img('logos/9aaaed5faad5b2e461e7fb4fb7126725.png',520)
LOGOW=b64img('logos/9107a91f4f63282d67bef49c09a7f8ff.png',520)
HERO=b64img('media/classroom.jpg',900,'JPEG',78)
GIRL=b64img('media/girl.jpg',700,'JPEG',80)

def people_cards():
    out=''
    for i,p in enumerate(PEOPLE):
        out+=('<button class="pp" type="button" aria-expanded="%s" data-i="%d"><span class="ph">%s</span><span class="pt"><span class="pr">%s</span><span class="pn">%s</span></span><span class="pc" aria-hidden="true">+</span></button>'
              '<div class="pb" %s>%s</div>')%('true' if i==0 else 'false',i,p[3],p[1],p[0],'' if i==0 else 'hidden',p[2])
    return out

CSS = """
:root{--ink:#0d1330;--blue:#2746fb;--gold:#efbc2c;--ground:#f3f6fd;--white:#fcfdff;--line:#d9e0f2;--mute:#5b6670;--soft:#3b4560;--tint:#e9edff;--green:#0a7a4b;--red:#b3261e;
--dm:'DM Sans',system-ui,sans-serif;--sg:'Space Grotesk',system-ui,sans-serif;--body:'Instrument Sans',system-ui,sans-serif;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{scroll-behavior:smooth}
body{background:var(--ground);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.5;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0}
a{color:inherit}
h1,h2,h3{font-family:var(--dm);font-weight:800;letter-spacing:-.04em;margin:0;text-wrap:balance}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;display:flex;align-items:center;justify-content:space-between;height:60px;margin:0 calc(-1 * max(16px,env(safe-area-inset-left,0px)));padding:0 max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));background:var(--white);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:30;background:var(--white)}
.top img{height:32px;width:auto;display:block}
.menu-btn{height:44px;padding:0 16px;border:1.5px solid var(--ink);background:var(--white);color:var(--ink);font:600 15px var(--body);cursor:pointer}
.menu{position:fixed;inset:0;z-index:40;background:var(--ink);color:#fff;padding:max(20px,env(safe-area-inset-top,0px)) max(20px,env(safe-area-inset-right,0px)) 24px max(20px,env(safe-area-inset-left,0px));display:flex;flex-direction:column}
.menu .row0{display:flex;justify-content:space-between;align-items:center;height:44px}
.menu .row0 img{height:30px}
.menu nav{display:flex;flex-direction:column;margin-top:24px;flex:1}
.menu nav a{font:800 40px/1.1 var(--dm);letter-spacing:-.04em;text-decoration:none;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.18);display:flex;justify-content:space-between}
.menu nav a.on{color:var(--gold)}
.menu .x{height:44px;padding:0 16px;border:1.5px solid #fff;background:transparent;color:#fff;font:600 15px var(--body);cursor:pointer}
.menu .credit{font-size:13px;color:rgba(255,255,255,.7)}
main section.view{display:none}
main section.view.on{display:block}
.wrap{padding-block:48px 0}
.eyebrow{font-size:14px;font-weight:600;color:var(--blue);display:flex;gap:8px;align-items:center}
h2.big{font-size:clamp(32px,9vw,44px);line-height:1.06;margin-top:12px}
.lead{font-size:18px;line-height:1.5;color:var(--soft);margin:16px 0 0;max-width:46ch}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 28px;font:600 17px var(--body);text-decoration:none;border:0;cursor:pointer;transition:background .4s var(--ease),color .4s var(--ease)}
.btn.k{background:var(--ink);color:#fff}
.btn.k:active,.btn.k:hover{background:var(--gold);color:var(--ink)}
.btn.b{background:var(--blue);color:#fff}
.btn.l{background:var(--white);color:var(--ink);border:1.5px solid var(--ink)}
.btn.l:active,.btn.l:hover{background:var(--gold);border-color:var(--gold)}
.ctas{display:flex;flex-direction:column;gap:10px;margin-top:28px}
.hero{margin:0 calc(-1 * max(16px,env(safe-area-inset-left,0px)));position:relative;min-height:560px;display:flex;flex-direction:column;justify-content:flex-end;color:#fff;background:#0d1330;overflow:hidden}
.hero .im{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 40%}
.hero .wash{position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,.74) 36%,rgba(0,0,0,.3) 66%,rgba(0,0,0,0) 90%)}
.hero .in{position:relative;padding:40px max(16px,env(safe-area-inset-right,0px)) 32px max(16px,env(safe-area-inset-left,0px))}
.hero h1{font-size:clamp(42px,12.5vw,60px);line-height:1;margin:14px 0 0}
.hero p{font-size:18px;color:rgba(255,255,255,.92);margin:14px 0 0;max-width:34ch}
.pill{display:inline-block;padding:8px 14px;background:rgba(255,255,255,.22);font-size:14px;font-weight:600}
.grid{display:grid;gap:2px;background:var(--line);padding:2px;margin-top:32px}
.grid.two{grid-template-columns:1fr 1fr}
.cell{padding:20px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;min-height:170px;transition:background .5s var(--ease),color .5s var(--ease);min-width:0}
.cell.b{background:var(--blue);color:#fff}
.cell.w{background:var(--white);color:var(--ink)}
.cell:active{background:var(--gold);color:var(--ink)}
.cell .lab{font-size:12px;font-weight:700;letter-spacing:.08em;opacity:.8}
.cell .t{font:800 24px/1.1 var(--dm);letter-spacing:-.03em}
.cell .d{font-size:14px;line-height:21px;margin-top:8px;opacity:.9}
.steps{display:flex;flex-direction:column;gap:10px;margin-top:28px}
.step{display:flex;gap:14px;align-items:flex-start;padding:18px;background:var(--white);border:1px solid var(--line)}
.step i{flex:none;width:30px;height:30px;border-radius:50%;background:var(--blue);color:#fff;font:600 14px/30px var(--body);text-align:center;font-style:normal}
.step b{display:block;font-size:17px}
.step span{font-size:14px;color:var(--soft)}
.stat{background:var(--white);padding:20px}
.stat b{display:block;font:800 44px/1 var(--dm);letter-spacing:-.04em;color:var(--blue)}
.stat span{font-size:14px;color:var(--soft)}
.plan{padding:24px;display:flex;flex-direction:column;gap:18px}
.plan.b{background:var(--blue);color:#fff}
.plan.w{background:var(--white)}
.plan .price{font:800 52px/1 var(--dm);letter-spacing:-.04em}
.plan ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px;font-size:15px}
.plan li::before{content:"\\2713\\00a0\\00a0";font-weight:700}
.plan hr{border:0;height:1px;background:currentColor;opacity:.25;width:100%;margin:0}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:5px 10px;background:var(--gold);color:var(--ink)}
.calc{background:var(--white);border:1px solid var(--line);padding:24px;margin-top:32px}
.calc .n{font:800 56px/1 var(--dm);letter-spacing:-.04em}
.calc .n small{font-size:20px;color:var(--soft);letter-spacing:-.02em;font-weight:700}
.rng{-webkit-appearance:none;appearance:none;width:100%;height:10px;background:var(--line);outline:none;margin:22px 0 6px}
.rng::-webkit-slider-thumb{-webkit-appearance:none;appearance:none;width:34px;height:34px;background:var(--blue);border:4px solid #fff;box-shadow:0 6px 16px rgba(39,70,251,.5);border-radius:50%}
.rng::-moz-range-thumb{width:26px;height:26px;background:var(--blue);border:4px solid #fff;border-radius:50%}
.res{display:grid;grid-template-columns:1fr 1fr;gap:2px;background:var(--line);padding:2px;margin-top:18px}
.res div{padding:14px;background:var(--white)}
.res div:first-child{background:var(--blue);color:#fff}
.res div:last-child{background:var(--gold)}
.res small{display:block;font-size:11px;font-weight:700;letter-spacing:.08em;opacity:.85}
.res b{font:800 22px var(--dm);letter-spacing:-.03em}
details{background:var(--white);border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;padding:18px;font-weight:600;font-size:17px;display:flex;justify-content:space-between;gap:12px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";flex:none;width:26px;height:26px;background:var(--ink);color:#fff;text-align:center;line-height:26px}
details[open] summary::after{content:"\\2212";background:var(--blue)}
details p{margin:0;padding:0 18px 18px;color:var(--soft);font-size:15px}
.faqs{border-top:2px solid var(--ink);margin-top:28px}
.pp{display:flex;width:100%;align-items:center;gap:14px;padding:12px;background:var(--white);border:0;border-bottom:1px solid var(--line);text-align:left;cursor:pointer;font-family:var(--body);color:var(--ink)}
.pp .ph{position:relative;flex:none;width:72px;height:72px;border-radius:50%;overflow:hidden;display:block}
.pp .pt{flex:1;min-width:0;display:flex;flex-direction:column}
.pp .pr{font-size:11px;font-weight:700;letter-spacing:.1em;color:var(--blue)}
.pp .pn{font:700 22px var(--sg);letter-spacing:-.02em}
.pp .pc{flex:none;width:28px;height:28px;background:var(--ink);color:#fff;text-align:center;line-height:28px;font-size:20px}
.pp[aria-expanded="true"]{background:var(--gold)}
.pp[aria-expanded="true"] .pr{color:var(--ink)}
.pp[aria-expanded="true"] .ph{width:96px;height:96px}
.pb{padding:14px 18px 18px;background:var(--white);border-bottom:1px solid var(--line);color:var(--soft);font-size:15px}
.team{border-top:2px solid var(--ink);margin-top:28px}
form{display:flex;flex-direction:column;gap:14px;margin-top:28px}
label{font-size:14px;font-weight:600}
input[type=text],input[type=email],input[type=tel],input[type=password],textarea{width:100%;height:52px;border:1.5px solid #6b7680;background:var(--white);padding:0 14px;font:16px var(--body);color:var(--ink);border-radius:0}
textarea{height:120px;padding:12px 14px;resize:vertical}
input:focus,textarea:focus,button:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid var(--gold);outline-offset:1px;border-color:var(--blue)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.tc{height:42px;padding:0 16px;border:1.5px solid var(--ink);background:var(--white);color:var(--ink);font:600 15px var(--body);cursor:pointer}
.tc[aria-pressed="true"]{background:var(--ink);color:#fff}
.ok{display:none;color:var(--green);font-weight:600}
.ok.on{display:block}
.road .cell{min-height:150px}
.tag{font-size:12px;font-weight:700;padding:4px 10px;display:inline-block}
.tag.live{background:var(--green);color:#fff}.tag.next{background:var(--gold);color:var(--ink)}.tag.later{background:var(--tint);color:var(--blue)}
.loginhero{margin:0 calc(-1 * max(16px,env(safe-area-inset-left,0px)));position:relative;height:200px;overflow:hidden}
.loginhero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.loginhero .wash{position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.88),rgba(0,0,0,.2) 80%,rgba(0,0,0,0))}
.loginhero h2{position:absolute;left:max(16px,env(safe-area-inset-left,0px));bottom:18px;color:#fff;font-size:34px}
.seg{display:grid;grid-template-columns:1fr 1fr;border:1.5px solid var(--ink)}
.seg button{height:44px;border:0;background:var(--white);font:600 15px var(--body);cursor:pointer;color:var(--ink)}
.seg button[aria-pressed="true"]{background:var(--ink);color:#fff}
.foot{margin:72px calc(-1 * max(16px,env(safe-area-inset-left,0px))) 0;border-top:2px solid var(--blue);background:#f6f8fd;padding:40px max(16px,env(safe-area-inset-right,0px)) calc(28px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px))}
.foot img{width:min(100%,360px);display:block}
.foot .links{display:grid;grid-template-columns:1fr 1fr;gap:4px 16px;margin-top:28px;font:600 20px var(--dm)}
.foot .links a{text-decoration:none;padding:8px 0}
.foot .em{margin-top:24px;font:600 20px var(--dm);word-break:break-word;user-select:all}
.foot .cr{margin-top:28px;font-size:13px;color:var(--mute);display:flex;flex-direction:column;gap:6px}
.foot .cr b{color:var(--blue)}
@media (min-width:700px){body{padding-left:max(32px,env(safe-area-inset-left,0px));padding-right:max(32px,env(safe-area-inset-right,0px))}.ctas{flex-direction:row}.grid.cols{grid-template-columns:repeat(2,1fr)}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

def cell(cls,lab,t,d='',extra=''):
    return '<div class="cell %s"><div class="lab">%s</div><div><div class="t">%s</div>%s</div></div>'%(cls,lab,t,('<div class="d">%s</div>'%d) if d else '')

def plan(cls,lab,price,per,feats,btn,chip=''):
    return ('<div class="plan %s"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lab" style="font-size:12px;font-weight:700;letter-spacing:.08em;opacity:.8">%s</span>%s</div><div><div class="price">%s</div><div style="font-size:14px;margin-top:6px;opacity:.85">%s</div></div><hr><ul>%s</ul>%s</div>')%(cls,lab,chip,price,per,''.join('<li>%s</li>'%f for f in feats),btn)

HOME=('<section class="view" id="v-home">'
 '<div class="hero"><img class="im" src="@@HERO@@" alt="Pupils in a classroom in blue and white uniforms"><div class="wash"></div><div class="in"><span class="pill">School register &#10022;</span><h1>Take the register in two minutes.</h1><p>Termy is the school register for Nigerian schools. Attendance first, then grades, timetable and statistics.</p><div class="ctas"><a class="btn k" href="#contact" style="background:#fcfdff;color:#0d1330">Book a demo &rarr;</a><a class="btn l" href="#teacher" style="background:transparent;color:#fff;border-color:#fff">Teacher access</a><a class="btn l" href="#login" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.5)">Admin log in</a></div></div></div>'
 '<div class="wrap"><div class="eyebrow"><span>&#10022;</span>How it works</div><h2 class="big">Three taps and your class is marked.</h2>'
 '<div class="steps"><div class="step"><i>1</i><div><b>Sign in</b><span>Use your school email.</span></div></div><div class="step"><i>2</i><div><b>Pick your class</b><span>Your pupils load straight away.</span></div></div><div class="step"><i>3</i><div><b>Mark the register</b><span>Present, absent or late. Done.</span></div></div></div></div>'
 '<div class="wrap"><div class="eyebrow"><span>&#10022;</span>What you get</div><h2 class="big">Built for the school computer, and the phone.</h2>'
 '<div class="grid two">'+cell('b','TODAY','24 / 26','registers marked')+cell('w','ABSENT','31','pupils across the school')+cell('w','IMPORT','Excel in','.xlsx and .csv class lists')+cell('b','TERMS','3','a year, with history kept')+'</div></div>'
 '<div class="wrap"><div class="eyebrow"><span>&#10022;</span>See it for yourself</div><h2 class="big">Book a short demo with your own class names.</h2><div class="ctas"><a class="btn k" href="#contact">Book a demo &rarr;</a><a class="btn l" href="#pricing">See pricing</a></div></div></section>')

PRICING=('<section class="view" id="v-pricing"><div class="wrap"><div class="eyebrow"><span>&#10022;</span>Pricing</div><h1 style="font-size:clamp(40px,11.5vw,56px);line-height:1.02;margin-top:14px">Simple pricing, <span style="color:var(--blue)">paid per term.</span></h1><p class="lead">Start free with attendance. Add grades, timetable and statistics when your school is ready.</p>'
 '<div class="grid" style="margin-top:32px">'
 +plan('b','STARTER','&#8358;0','Up to 60 pupils, one class set',['Daily attendance','Absent today list','Excel import','Works on slow Wi-Fi'],'<a class="btn k" href="#contact">Start free &rarr;</a>')
 +plan('b','SCHOOL','&#8358;1,500','Per pupil, per term',['Everything in Starter','Grades and report cards','Timetable','Statistics and term history','Admin and teacher roles'],'<a class="btn k" href="#contact" style="background:var(--gold);color:var(--ink)">Book a demo &rarr;</a>','<span class="chip">Most schools</span>')
 +plan('b','NETWORK','Custom','Several campuses',['Everything in School','Roll-up across campuses','On-site onboarding','Priority support'],'<a class="btn k" href="#contact">Talk to us &rarr;</a>')
 +plan('w','BOARDING ADD-ON','+ Roll','For boarding schools, on any plan. Pricing on request.',['Morning and night dorm roll call','House and dormitory lists','Exeat and visiting-day log','More boarding tools later'],'<a class="btn k" href="#contact">Ask about boarding &rarr;</a>','<span class="chip">Coming soon</span>')
 +'</div>'
 '<div class="calc"><div class="eyebrow">Try it: slide to your school size</div><div class="n"><span id="pn">450</span> <small>pupils</small></div><input class="rng" id="pr" type="range" min="20" max="2000" step="10" value="450" aria-label="Number of pupils"><div style="display:flex;justify-content:space-between;font-size:12px;color:var(--mute)"><span>20</span><span>1,000</span><span>2,000</span></div>'
 '<div class="res"><div><small>PLAN</small><b id="rp">School</b></div><div><small>PER TERM</small><b id="rt">&#8358;675,000</b></div><div><small>PER YEAR (3 TERMS)</small><b id="ry">&#8358;2,025,000</b></div><div><small>PER PUPIL, PER MONTH</small><b id="rm">&#8358;375</b></div></div><p style="font-size:12px;color:var(--mute);margin:14px 0 0">Prices are placeholders until we confirm them with your school.</p></div></div>'
 '<div class="wrap"><div class="eyebrow"><span>&#10022;</span>Questions</div><h2 class="big">Things schools ask us.</h2><div class="faqs">'
 '<details><summary>Is it really free for a small school?</summary><p>Yes. Up to 60 pupils you get daily attendance for free.</p></details>'
 '<details><summary>How do we pay?</summary><p>Once per term, per pupil, by bank transfer. We send an invoice before the term starts.</p></details>'
 '<details><summary>Do we need good internet?</summary><p>No. Termy is built for ordinary school computers and slow connections.</p></details>'
 '<details><summary>Do you support boarding schools?</summary><p>Boarding roll call is coming as an add-on for any plan: morning and night dorm roll call, house lists, and exeat and visiting-day records.</p></details>'
 '<details><summary>Can we move our pupils over from Excel?</summary><p>Yes. Import a spreadsheet of names and classes and Termy sets up your registers.</p></details></div></div></section>')

def road(tag,t,d,cls): return '<div class="cell %s"><div style="display:flex;justify-content:space-between"><span class="lab">ROADMAP</span><span class="tag %s">%s</span></div><div><div class="t">%s</div><div class="d">%s</div></div></div>'%(cls,tag.lower(),tag,t,d)
ABOUT=('<section class="view" id="v-about"><div class="wrap"><div class="eyebrow"><span>&#10022;</span>About Termy</div><h1 style="font-size:clamp(40px,11.5vw,56px);line-height:1.02;margin-top:14px">Registers should take a minute, <span style="color:var(--blue)">not a morning.</span></h1><p class="lead">Every morning, teachers copy names into a book, count ticks and carry the book to the office. By the end of term, nobody can tell you who was away most. We wanted a register that is faster than the book and runs on the computers schools already have.</p>'
 '<div class="grid two"><div class="stat"><b id="c1" data-to="3">3</b><span>terms in every school year</span></div><div class="stat"><b id="c2" data-to="1" data-suf=" min">1 min</b><span>target to mark a class</span></div><div class="stat"><b id="c3" data-to="1366">1366</b><span>pixel wide screens we design for</span></div><div class="stat"><b id="c4" data-to="0" data-from="24">0</b><span>paper registers to carry home</span></div></div><p style="font-size:12px;color:var(--mute);margin:10px 0 0">These are design targets, not customer numbers.</p></div>'
 '<div class="wrap"><div class="eyebrow"><span>&#10022;</span>What we believe</div><h2 class="big">Four rules we design by.</h2><div class="grid">'
 +cell('b','01','Built for the school computer','Designed for slow connections and the screens most staff rooms have.')+cell('w','02','Teachers first','Marking a register takes a minute. Every screen is built around the teacher at the front of the class.')+cell('b','03','Your data stays yours','Export your records to Excel at any time.')+cell('w','04','Made for Nigerian terms','Three terms, day, month and year dates, and names written the way you write them.')+'</div></div>'
 '<div class="wrap road"><div class="eyebrow"><span>&#10022;</span>Roadmap</div><h2 class="big">Attendance first, then the rest.</h2><div class="grid">'
 +road('Live','Attendance','Take the register, see who is absent today, keep a history.','b')+road('Next','Grades','Enter scores once and get report cards for all three terms.','w')+road('Later','Timetable','Plan the week for every class and teacher.','b')+road('Later','Statistics','Attendance and results across the term, class by class.','w')+'</div></div></section>')

TEAM=('<section class="view" id="v-team"><div class="wrap"><div class="eyebrow"><span>&#10022;</span>Team</div><h1 style="font-size:clamp(40px,11.5vw,56px);line-height:1.02;margin-top:14px">The people <span style="color:var(--blue)">behind Termy.</span></h1><p class="lead">Tap a name to meet them.</p><div class="team" id="team">@@PEOPLE@@</div><p style="font-size:12px;color:var(--mute);margin:12px 0 0">Portraits are illustrated stand-ins. Names marked "Name to add" are waiting for real people.</p></div></section>')

CONTACT=('<section class="view" id="v-contact"><div class="wrap"><div class="eyebrow"><span>&#10022;</span>Contact</div><h1 style="font-size:clamp(40px,11.5vw,56px);line-height:1.02;margin-top:14px">Let us talk about <span style="color:var(--blue)">your school.</span></h1><p class="lead">Book a demo, ask about pricing or tell us what your staff room needs.</p>'
 '<form id="cf"><div class="eyebrow">What can we help with?</div><div class="chips" id="topics"><button type="button" class="tc" aria-pressed="true">Book a demo</button><button type="button" class="tc" aria-pressed="false">Pricing question</button><button type="button" class="tc" aria-pressed="false">Support</button><button type="button" class="tc" aria-pressed="false">Partnership</button></div>'
 '<div><label for="f1">Your name</label><input id="f1" type="text" autocomplete="name"></div><div><label for="f2">School name</label><input id="f2" type="text"></div><div><label for="f3">Email</label><input id="f3" type="email" autocomplete="email"></div><div><label for="f4">Phone or WhatsApp</label><input id="f4" type="tel" autocomplete="tel"></div><div><label for="f5">Tell us a little about your school</label><textarea id="f5"></textarea></div>'
 '<button class="btn k" type="submit" id="send">Send message &rarr;</button><div class="ok" id="ok">Thank you. We will reply within one school day.</div></form>'
 '<div class="grid two">'+cell('b','EMAIL','hello@termy.example','We reply within one school day')+cell('w','WHATSAPP','+234 800 000 0000','Placeholder number')+cell('w','OFFICE','Lagos, Nigeria','Visits by appointment')+cell('b','HOURS','Mon to Fri','8am to 5pm WAT')+'</div></div></section>')

LOGIN=('<section class="view" id="v-login"><div class="loginhero"><img src="@@GIRL@@" alt="A pupil smiling at her desk"><div class="wash"></div><h2 id="lh">Admin sign in</h2></div><div class="wrap" style="padding-top:28px"><div class="seg" role="group" aria-label="Sign in method"><button type="button" id="sm1" aria-pressed="true">Admin</button><button type="button" id="sm2" aria-pressed="false">Class teacher</button></div>'
 '<form id="lf"><div id="lemail" style="display:flex;flex-direction:column;gap:14px"><div style="font:700 18px var(--sg)">Model College, Ikeja</div><div style="font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--blue)">FOR SCHOOL ADMINS ONLY</div><div><label for="l1">Email</label><input id="l1" type="email" value="teacher@school.example"></div><div><label for="l2">Password</label><input id="l2" type="password" value="password123"></div></div>'
 '<div id="lcode" hidden style="display:none;flex-direction:column;gap:14px"><div><label for="l3">Your class code</label><input id="l3" type="text" maxlength="6" placeholder="JSS1A7" autocomplete="off" style="height:64px;font:700 30px var(--sg);letter-spacing:.3em;text-align:center;text-transform:uppercase"></div><div id="lhint" style="font-size:13px;color:var(--mute)">Try the demo code JSS1A7.</div><div id="lfound" hidden style="padding:14px;border:1.5px solid var(--green);background:#eefaf4"><b style="font:700 18px var(--sg)">JSS 1A</b><div style="font-size:14px;color:var(--soft)">Model College, Ikeja &middot; 26 pupils &middot; Class teacher: Mrs Okonkwo</div></div></div>'
 '<button class="btn b" type="submit" id="lgo">Continue</button><div id="lmsg" class="ok"></div></form><p style="font-size:14px;color:var(--mute);text-align:center">New school? Your Termy admin sends you an invite by email. <a href="#contact" style="color:var(--blue);font-weight:600">Contact us</a></p></div></section>')

FOOT=('<footer class="foot"><img src="@@LOGO@@" alt="Termy"><div class="em">hello@termy.example</div><div class="links"><a href="#pricing">Pricing</a><a href="#about">About</a><a href="#team">Team</a><a href="#contact">Contact</a><a href="#teacher">Teacher access</a><a href="#login">Admin log in</a></div><div class="cr"><span>&copy; 2026 Termy. All rights reserved.</span><span>Design by <b>NORI STUDIO</b></span></div></footer>')

JS = """
(function(){
var views=['home','pricing','about','team','contact','login'];var teacher=false;
var menu=document.getElementById('menu');
function show(){
 var h=(location.hash||'').replace('#','');
 teacher=(h==='teacher');if(teacher)h='login';
 if(views.indexOf(h)<0)h='home';
 views.forEach(function(v){var el=document.getElementById('v-'+v);if(el)el.classList.toggle('on',v===h);});
 var links=menu.querySelectorAll('nav a');
 for(var i=0;i<links.length;i++){links[i].classList.toggle('on',links[i].getAttribute('href')==='#'+(teacher?'teacher':h));}
 menu.hidden=true;
 if(h==='login'){mode(teacher);}
 window.scrollTo(0,0);
 if(h==='about')countUp();
}
window.addEventListener('hashchange',show);
document.getElementById('mb').addEventListener('click',function(){menu.hidden=false;});
document.getElementById('mx').addEventListener('click',function(){menu.hidden=true;});
function money(v){return '\\u20a6'+String(Math.round(v)).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');}
var pr=document.getElementById('pr');
function calc(){var n=parseInt(pr.value,10)||0,free=n<=60,t=free?0:n*1500;
 document.getElementById('pn').textContent=String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');
 document.getElementById('rp').textContent=free?'Starter':(n>1500?'Network':'School');
 document.getElementById('rt').textContent=free?'Free':money(t);
 document.getElementById('ry').textContent=free?'Free':money(t*3);
 document.getElementById('rm').textContent=free?'Free':money(375);}
pr.addEventListener('input',calc);calc();
var pps=document.querySelectorAll('.pp');
for(var i=0;i<pps.length;i++){pps[i].addEventListener('click',function(){
 var open=this.getAttribute('aria-expanded')==='true';
 for(var j=0;j<pps.length;j++){pps[j].setAttribute('aria-expanded','false');pps[j].nextElementSibling.hidden=true;pps[j].querySelector('.pc').textContent='+';}
 if(!open){this.setAttribute('aria-expanded','true');this.nextElementSibling.hidden=false;this.querySelector('.pc').textContent='\\u2212';}
});}
var tcs=document.querySelectorAll('.tc');
for(var k=0;k<tcs.length;k++){tcs[k].addEventListener('click',function(){for(var m=0;m<tcs.length;m++)tcs[m].setAttribute('aria-pressed','false');this.setAttribute('aria-pressed','true');document.getElementById('ok').classList.remove('on');});}
document.getElementById('cf').addEventListener('submit',function(e){e.preventDefault();document.getElementById('ok').classList.add('on');document.getElementById('send').firstChild.nodeValue='Sent ';});
var s1=document.getElementById('sm1'),s2=document.getElementById('sm2'),le=document.getElementById('lemail'),lc=document.getElementById('lcode');
function mode(code){document.getElementById('lh').textContent=code?'Teacher access':'Admin sign in';s1.setAttribute('aria-pressed',code?'false':'true');s2.setAttribute('aria-pressed',code?'true':'false');le.style.display=code?'none':'flex';lc.style.display=code?'flex':'none';lc.hidden=!code;}
s1.addEventListener('click',function(){mode(false);});s2.addEventListener('click',function(){mode(true);});
var l3=document.getElementById('l3'),hint=document.getElementById('lhint');
l3.addEventListener('input',function(){var v=l3.value.toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,6);l3.value=v;
 var lf=document.getElementById('lfound');lf.hidden=(v!=='JSS1A7');
 if(v==='JSS1A7'){hint.textContent='Class found.';hint.style.color='var(--green)';}
 else if(v.length===6){hint.textContent='We could not find that code. Check it and try again.';hint.style.color='var(--red)';}
 else{hint.textContent='Try the demo code MCI482.';hint.style.color='var(--mute)';}});
document.getElementById('lf').addEventListener('submit',function(e){e.preventDefault();var m=document.getElementById('lmsg');m.textContent=s2.getAttribute('aria-pressed')==='true'?'This is a design preview. Next, your class register would open.':'This is a design preview, so sign in is switched off.';m.classList.add('on');});
var counted=false;
function countUp(){
 if(counted)return;counted=true;
 var reduce=false;try{reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}
 var els=document.querySelectorAll('.stat b');
 if(reduce)return;
 var t0=null;
 function tick(now){if(!t0)t0=now;var p=Math.min(1,(now-t0)/1800),e=1-Math.pow(1-p,4);
  for(var i=0;i<els.length;i++){var el=els[i],to=parseFloat(el.getAttribute('data-to')),from=parseFloat(el.getAttribute('data-from'))||0;el.textContent=Math.round(from+(to-from)*e)+(el.getAttribute('data-suf')||'');}
  if(p<1)requestAnimationFrame(tick);}
 requestAnimationFrame(tick);
}
show();
})();
"""

exec(open('mobile/extra.py').read())
FLATM = '/* no drop shadows (Jojo 14/12) */\n.mbar,.mcard,.bC,.bc,.core,.cell,.plan,.calc,.demo form,.gi{box-shadow:none!important}\n.rng::-webkit-slider-thumb{box-shadow:none!important}\n.rng::-moz-range-thumb{box-shadow:none!important}\n'
exec(open('mobile/shad_m.py').read())
exec(open('mobile/menu_m.py').read())
exec(open('mobile/bento_m.py').read())
html=('<title>Termy Mobile Site</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
 '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@500;600;700&display=swap">\n'
 '<style>'+CSS+'</style>\n<style>'+FLATM+'</style>\n'
 '<header class="top"><a href="#home" aria-label="Termy home"><img src="@@LOGO@@" alt="Termy"></a><button class="menu-btn" id="mb" type="button" aria-label="Open menu">Menu</button></header>\n'
 '<div class="menu" id="menu" hidden role="dialog" aria-label="Menu"><div class="mwrap"><button class="mbar" id="mx" type="button" aria-label="Close menu"><span class="xc"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></span><span class="xl">Close</span></button><div class="mcard"><nav><a href="#pricing">Pricing</a><a href="#about">About</a><a href="#team">Team</a><a href="#contact">Contact</a></nav><div class="msub"><a href="#teacher">Teacher access</a><a href="#login">Admin log in</a><a href="#contact">Book a demo</a></div></div></div></div>\n'
 '<main>'+HOME+PRICING+ABOUT+TEAM.replace('@@PEOPLE@@',people_cards())+CONTACT+LOGIN+'</main>\n'+FOOT+'\n<script>'+JS+'</script>\n<script>'+JS2+'</script>\n')
html=html.replace('@@HERO@@',HERO).replace('@@GIRL@@',GIRL).replace('@@LOGOW@@',LOGOW).replace('@@LOGO@@',LOGO)
open('mobile/index.html','w').write(html)
print(len(html))
