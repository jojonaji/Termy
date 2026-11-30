import re as _re
TMARK='<svg viewBox="0 0 1929 1838" width="46" height="44" aria-hidden="true"><path d="M43 105H1250V1805H767V588H43Z" fill="#2746fb"/><rect x="1321" y="105" width="517" height="494" fill="#efbc2c"/></svg>'
NAMES=[('Adebayo Okonkwo','P',96),('Chiamaka Eze','P',98),('Fatima Abubakar','A',84),('Tunde Ibrahim','P',95),('Ngozi Obi','L',91),('Emeka Nwankwo','P',97),('Aisha Bello','P',94),('Segun Adeyemi','A',86)]
def pillc(k): return {'P':('Present','#0a7a4b','#fff'),'A':('Absent','#b3261e','#fff'),'L':('Late','#efbc2c','#0d1330')}[k]
def card_dt(i,n):
    nm,k,p=n; lab,bg,fg=pillc(k); ini=nm.split()[0][0]+nm.split()[1][0]
    return '<div class="bc"><span class="av">%s</span><span class="bt"><b>%s</b><small>JSS1A/%03d</small></span><span class="st" style="background:%s;color:%s">%s</span></div>'%(ini,nm,i+1,bg,fg,lab)
def card_sk(i,n):
    return '<div class="bc"><span class="av sk"></span><span class="bt"><b class="skb" style="width:%dpx"></b><small class="skb" style="width:54px"></small></span><span class="st skb" style="width:52px;height:22px"></span></div>'%(96+(i*13)%40)
def belt_row(top,start,dur,off,ang):
    cards=[NAMES[(start+i)%8] for i in range(8)]
    dt=''.join(card_dt(start+i,c) for i,c in enumerate(cards)); sk=''.join(card_sk(start+i,c) for i,c in enumerate(cards))
    return ('<div class="brow" style="top:%dpx;transform:rotate(%sdeg)"><div class="lay sk"><div class="trk" data-dur="%d" data-off="%d">%s%s</div></div><div class="lay dt"><div class="trk" data-dur="%d" data-off="%d">%s%s</div></div></div>')%(top,ang,dur,off,sk,sk,dur,off,dt,dt)
BELT=('<div class="belt" aria-hidden="true">'+belt_row(66,0,34,0,-3)+belt_row(130,3,42,-14,0)+belt_row(194,5,38,-8,3)+'<div class="beam"></div><div class="core">'+TMARK+'</div></div>')
def gicon(label,svg,c1,c2,y):
    return '<div class="gw" style="--y:%dpx"><div class="gi" style="--c1:%s;--c2:%s">%s</div><span>%s</span></div>'%(y,c1,c2,svg,label)
S='<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
ICONS=('<div class="icons">'
 +gicon('Attendance',S%'<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/>','#7d9bff','#2746fb',34)
 +gicon('Absent today',S%'<circle cx="9" cy="8" r="4"/><path d="M2 21v-1a6 6 0 0 1 12 0v1"/><path d="M17 8l5 5M22 8l-5 5"/>','#ff8a8a','#e5484d',12)
 +gicon('Import',S%'<path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M4 19h16"/>','#ffcf5c','#e08a00',0)
 +gicon('History',S%'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>','#a28bff','#5b3df0',12)
 +gicon('Help',S%'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 1-1 1.7"/><path d="M12 17h.01"/>','#6fe0b0','#0a7a4b',34)
 +'</div>')
STATEMENT=' '.join('<span>%s</span>'%w for w in 'Registers should be quick, accurate and calm. Termy keeps the whole term in one place, so nobody has to count ticks in a book again.'.split())
def trow(l,a,b,c): return '<div class="tr"><span class="tl">%s</span><span class="tc">%s</span><span class="tc t">%s</span><span class="tc">%s</span></div>'%(l,a,b,c)
CMP=('<div class="cmpt"><div class="tr th"><span class="tl"></span><span class="tc">Paper</span><span class="tc t">Termy</span><span class="tc">Sheets</span></div>'
 +trow('Marked in a minute','&ndash;','&#10003;','&ndash;')+trow('Absent today at a glance','&ndash;','&#10003;','&ndash;')+trow('Term history kept','&ndash;','&#10003;','&#10003;')+trow('Works on slow Wi-Fi','&#10003;','&#10003;','&ndash;')+trow('Report cards','&ndash;','&#10003;','&ndash;')+'</div>')
def shcard(dx,dy,r,d,nm,k,x,y):
    lab,bg,fg=pillc(k)
    return '<div class="sh" data-dx="%d" data-dy="%d" data-r="%d" data-d="%d" style="left:%s;top:%s"><span class="av">%s</span><span class="bt"><b>%s</b></span><span class="st" style="background:%s;color:%s">%s</span></div>'%(dx,dy,r,d,x,y,nm.split()[0][0]+nm.split()[1][0],nm.split()[0],bg,fg,lab)
DEMO=('<div class="demo"><i class="bl bA" style="background:#2746fb"></i><i class="bl bB" style="background:#e5484d"></i><i class="bl bC" style="background:#efbc2c"></i>'
 +shcard(-120,-150,-8,0,'Adebayo Okonkwo','P','50%','46%')+shcard(130,-120,7,-1,'Fatima Abubakar','A','50%','46%')+shcard(-140,110,6,-2,'Tunde Ibrahim','P','50%','46%')+shcard(140,150,-6,-3,'Ngozi Obi','L','50%','46%')+shcard(10,-190,4,-4,'Emeka Nwankwo','P','50%','46%')
 +'<div class="dg"><div class="eyebrow" style="color:#0d1330"><span>&#10022;</span>Book a demo</div><h2 class="big" style="color:#0d1330">See Termy with your own class names.</h2>'
 '<form id="df"><label for="d1">Your name</label><input id="d1" type="text"><label for="d2">School</label><input id="d2" type="text"><label for="d3">Email</label><input id="d3" type="email"><button class="btn k" type="submit" id="dsend">Request a demo &rarr;</button><div class="ok" id="dok">Thank you. We will reply within one school day.</div></form></div></div>')
HOME=('<section class="view" id="v-home">'
 '<div class="phero hero2"><i class="bl bA"></i><i class="bl bB"></i><i class="bl bC"></i><div class="wrap in" style="padding-block:44px 8px"><span class="pill2">School register &#10022;</span><h1 id="h1" class="hh">Take the register in two minutes.</h1><p class="lead">Termy is the school register for Nigerian schools. Attendance first, then grades, timetable and statistics.</p><div class="ctas"><a class="btn k" href="#contact">Book a demo &rarr;</a><a class="btn l" href="#teacher">Teacher access</a></div></div>'+BELT+'</div>'
 '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>One school, one place</div><h2 class="big">Everything your staff room needs.</h2>'+ICONS+'</div>'
 '<div class="wrap rv"><p class="wf">'+STATEMENT+'</p></div>'
 '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>Compared</div><h2 class="big">Why schools move off the book.</h2>'+CMP+'</div>'
 '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>What you get</div><h2 class="big">Built for the school computer, and the phone.</h2><div class="grid two">'+cell('b','TODAY','24 / 26','registers marked')+cell('w','ABSENT','31','pupils across the school')+cell('w','IMPORT','Excel in','.xlsx and .csv class lists')+cell('b','TERMS','3','a year, with history kept')+'</div></div>'
 '<div class="wrap rv"><div class="eyebrow"><span>&#10022;</span>How it works</div><h2 class="big">Three taps and your class is marked.</h2><div class="steps"><div class="step"><i>1</i><div><b>Sign in</b><span>Use your school email.</span></div></div><div class="step"><i>2</i><div><b>Pick your class</b><span>Your pupils load straight away.</span></div></div><div class="step"><i>3</i><div><b>Mark the register</b><span>Present, absent or late. Done.</span></div></div></div></div>'
 '<div class="wrap rv" style="padding-top:64px">'+DEMO+'</div></section>')
FOOT=('<footer class="foot2"><i class="bl bA" style="background:#2746fb;opacity:.28"></i><i class="bl bB" style="background:#8a5cff;opacity:.22"></i><i class="bl bC" style="background:#ff6b6b;opacity:.26"></i><i class="bl bD" style="background:#efbc2c;opacity:.4"></i>'
 '<div class="fin"><div><div class="eyebrow"><span>&#10022;</span>Book a demo</div><h2 class="fh">Interested in working together, <span>trying Termy at your school or simply learning more?</span></h2><a class="btn k" href="#contact" style="margin-top:28px">Book a demo &rarr;</a></div>'
 '<div><img class="giant" src="@@LOGO@@" alt="Termy"><div style="margin-top:20px;font-size:15px;color:var(--mute)">Write to us at:</div><div class="em">hello@termy.example</div><div class="links"><a href="#pricing">Pricing</a><a href="#about">About</a><a href="#team">Team</a><a href="#contact">Contact</a><a href="#teacher">Teacher access</a><a href="#login">Admin log in</a></div>'
 '<div class="cr"><span>&copy; 2026 Termy. All rights reserved.</span><span>Design by <b>NORI STUDIO</b></span></div></div></div></footer>')
def phero(sec):
    pat=_re.compile(r'<div class="wrap">(<div class="eyebrow">.*?</div><h1.*?</h1><p class="lead">.*?</p>)',_re.S)
    return pat.sub(r'<div class="phero"><i class="bl bA"></i><i class="bl bB"></i><i class="bl bC"></i><div class="wrap in">\1</div></div><div class="wrap" style="padding-top:8px">',sec,count=1)
PRICING=phero(PRICING); ABOUT=phero(ABOUT); TEAM=phero(TEAM); CONTACT=phero(CONTACT)
CSS+= """
.phero{position:relative;overflow:hidden;margin:0 calc(-1 * max(16px,env(safe-area-inset-left,0px)));padding-inline:max(16px,env(safe-area-inset-left,0px));background-image:linear-gradient(#dde4f6 1px,transparent 1px),linear-gradient(90deg,#dde4f6 1px,transparent 1px);background-size:48px 48px;background-position:-1px -1px}
.phero .wrap.in{position:relative;padding-block:44px 40px}
.bl{position:absolute;border-radius:50%;filter:blur(64px);pointer-events:none;will-change:transform;display:block}
.bA{left:-30%;top:-20%;width:90%;height:70%;background:#2746fb;opacity:.2}
.bB{right:-30%;top:10%;width:80%;height:60%;background:#efbc2c;opacity:.28}
.bC{left:20%;bottom:-20%;width:70%;height:50%;background:#ff6b6b;opacity:.16}
.pill2{display:inline-block;padding:8px 14px;background:rgba(39,70,251,.1);color:var(--blue);font-size:14px;font-weight:600}
.hh{font-size:clamp(44px,13vw,64px);line-height:1;margin:16px 0 0}
.hh .w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.12em;margin-bottom:-.12em}
.hh .w i{display:inline-block;font-style:normal;transition:transform 1.1s var(--ease)}
.js .hh .w i{transform:translateY(112%) rotate(6deg)}
.js .hh.go .w i{transform:none}
.hero2 .lead,.hero2 .ctas{position:relative}
.belt{position:relative;height:250px;margin-top:0;--g:34px;--cx:30%}
.brow{position:absolute;left:0;right:0;height:54px;transform-origin:50% 50%}
.lay{position:absolute;inset:0;overflow:hidden}
.lay.sk{clip-path:inset(0 70% 0 0)}
.lay.dt{clip-path:inset(0 0 0 30%)}
.trk{position:absolute;left:0;top:0;display:flex;gap:var(--g);padding-right:var(--g);width:max-content;will-change:transform}
.bc{width:188px;height:54px;flex:none;display:flex;align-items:center;gap:10px;padding:0 12px;background:var(--white);border:1px solid var(--line);box-shadow:0 8px 20px rgba(39,70,251,.08)}
.av{width:36px;height:36px;flex:none;background:var(--tint);color:var(--blue);font:700 13px/36px var(--body);text-align:center}
.av.sk{background:#e4e8f2}
.bt{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.bt b{font:600 14px var(--sg);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bt small{font-size:11px;color:var(--mute)}
.skb{display:block;height:12px;background:#e4e8f2}
.st{font-size:11px;font-weight:700;padding:5px 8px;flex:none}
.beam{position:absolute;left:30%;top:0;bottom:0;width:3px;margin-left:-1.5px;background:linear-gradient(180deg,rgba(39,70,251,0),#2746fb 22%,#2746fb);pointer-events:none}
.core{position:absolute;left:30%;top:0;width:60px;height:60px;margin-left:-30px;border-radius:22.5%;background:linear-gradient(180deg,#fff,#dfe6ff);box-shadow:0 18px 36px rgba(39,70,251,.38),inset 0 0 0 1px #fff,inset 0 -6px 10px rgba(39,70,251,.14);display:flex;align-items:center;justify-content:center;z-index:2}
.core::before{content:"";position:absolute;left:3px;right:3px;top:3px;height:46%;border-radius:16px 16px 60% 60%/16px 16px 12px 12px;background:linear-gradient(180deg,rgba(255,255,255,.9),rgba(255,255,255,.1))}
.core svg{position:relative}
.icons{display:flex;justify-content:space-between;align-items:flex-start;gap:6px;margin-top:36px;padding-bottom:30px}
.gw{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:var(--y);will-change:transform}
.gw span{font-size:11px;font-weight:600;text-align:center;line-height:1.2}
.gi{position:relative;width:min(58px,15vw);aspect-ratio:1;border-radius:22.5%;display:flex;align-items:center;justify-content:center;background:radial-gradient(ellipse 80% 50% at 50% 108%,rgba(255,255,255,.38),rgba(255,255,255,0) 70%),linear-gradient(160deg,var(--c1),var(--c2));box-shadow:0 14px 22px rgba(13,19,48,.28),0 2px 3px rgba(13,19,48,.2),inset 0 0 0 1px rgba(255,255,255,.4),inset 0 0 12px rgba(255,255,255,.4),inset 0 0 26px var(--c1),inset 0 -6px 10px rgba(0,0,0,.16)}
.gi::before{content:"";position:absolute;left:3px;right:3px;top:3px;height:48%;border-radius:14px 14px 60% 60%/14px 14px 10px 10px;background:linear-gradient(180deg,rgba(255,255,255,.7),rgba(255,255,255,.08))}
.gi svg{position:relative;filter:drop-shadow(0 0 5px rgba(255,255,255,.7)) drop-shadow(0 2px 2px rgba(0,0,0,.3));width:52%;height:auto}
.wf{font:800 clamp(28px,8vw,40px)/1.12 var(--dm);letter-spacing:-.035em;margin:0}
.wf span{color:#c6ccdc;transition:color .25s linear}
.wf span.on{color:var(--ink)}
.cmpt{margin-top:28px;border-top:2px solid var(--ink)}
.tr{display:flex;align-items:stretch;border-bottom:1px solid var(--line);background:var(--white)}
.tr .tl{flex:1;min-width:0;padding:14px 12px;font-size:14px;font-weight:500}
.tr .tc{width:68px;flex:none;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:600}
.tr .tc.t{background:var(--blue);color:#fff;border-bottom:1px solid rgba(255,255,255,.22)}
.tr.th .tc{font:800 14px var(--dm);padding:14px 0}
.demo{position:relative;overflow:hidden;min-height:620px;display:flex;align-items:center;padding:28px 16px;background:linear-gradient(180deg,#eaf0ff,#fff5df);border:1px solid var(--line)}
.demo .bl{filter:blur(56px);opacity:.4}
.demo .dg{position:relative;z-index:2;width:100%}
.demo form{margin-top:20px;padding:18px;background:rgba(252,253,255,.62);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.9);box-shadow:0 24px 60px rgba(39,70,251,.18)}
.sh{position:absolute;margin:-24px 0 0 -90px;width:180px;z-index:1;display:flex;align-items:center;gap:8px;padding:8px 10px;background:rgba(252,253,255,.8);border:1px solid rgba(255,255,255,.9);opacity:0;will-change:transform,opacity,filter}
.sh .bt b{font-size:12px}
.foot2{position:relative;overflow:hidden;margin:72px calc(-1 * max(16px,env(safe-area-inset-left,0px))) 0;border-top:2px solid var(--blue);background:#f6f8fd;min-height:100svh;padding:64px max(16px,env(safe-area-inset-right,0px)) calc(28px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));display:flex}
.foot2 .bl{filter:blur(70px)}
.foot2 .fin{position:relative;z-index:1;display:flex;flex-direction:column;justify-content:space-between;gap:48px;width:100%}
.fh{font:700 clamp(30px,8.6vw,44px)/1.12 var(--dm);letter-spacing:-.03em;margin:16px 0 0}
.fh span{color:rgba(13,19,48,.42)}
.foot2 .giant{width:100%;display:block}
.foot2 .em{font:600 22px var(--dm);margin-top:6px;word-break:break-word;user-select:all}
.foot2 .links{display:grid;grid-template-columns:1fr 1fr;gap:2px 16px;margin-top:20px;font:600 20px var(--dm)}
.foot2 .links a{text-decoration:none;padding:7px 0}
.foot2 .cr{margin-top:28px;font-size:13px;color:var(--mute);display:flex;flex-direction:column;gap:6px}
.foot2 .cr b{color:var(--blue)}
.js .rv{opacity:.35;transform:translateY(40px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
.js .rv.in{opacity:1;transform:none}
.cell.b:active{background:var(--white);color:var(--ink)}
.cell.w:active{background:var(--gold)}
.js .view.enter{opacity:0;transform:translateY(18px)}
.view{transition:opacity .6s var(--ease),transform .6s var(--ease)}
.menu nav a{transition:padding-left .4s var(--ease),color .3s}
.menu nav a:active{padding-left:12px;color:var(--gold)}
@media (prefers-reduced-motion:reduce){.js .rv,.js .view.enter{opacity:1!important;transform:none!important}.js .hh .w i{transform:none!important}}
"""
JS2 = r"""
(function(){
var root=document.documentElement;root.classList.add('js');
var reduce=false;try{reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}
var h1=document.getElementById('h1');
if(h1){var words=h1.textContent.split(' ');h1.innerHTML=words.map(function(w,i){return '<span class="w"><i style="transition-delay:'+(i*90+120)+'ms">'+w+'</i></span>';}).join(' ');}
function goHero(){if(h1){h1.classList.remove('go');void h1.offsetWidth;requestAnimationFrame(function(){requestAnimationFrame(function(){h1.classList.add('go');});});}}
goHero();
var rvs=[].slice.call(document.querySelectorAll('.rv'));
function revealCheck(){var h=window.innerHeight||800;rvs.forEach(function(el){if(el.offsetParent===null){return;}var r=el.getBoundingClientRect();if(r.top<h*0.92){el.classList.add('in');}});}
function wordFill(){var ws=document.querySelectorAll('.wf span');if(!ws.length||ws[0].offsetParent===null)return;var h=window.innerHeight||800;var n=ws.length;var r=ws[0].parentNode.getBoundingClientRect();var p=Math.max(0,Math.min(1,(h*0.85-r.top)/(Math.max(r.height,200)+h*0.25)));var k=Math.round(p*n*1.05);for(var i=0;i<n;i++){ws[i].classList.toggle('on',i<k);}}
function enter(){var v=document.querySelector('main .view.on');if(!v)return;v.classList.add('enter');requestAnimationFrame(function(){requestAnimationFrame(function(){v.classList.remove('enter');});});if(v.id==='v-home')goHero();revealCheck();wordFill();}
window.addEventListener('hashchange',function(){setTimeout(enter,20);});
window.addEventListener('scroll',function(){revealCheck();wordFill();},{passive:true});
var t0=null;
function frame(now){
 if(t0===null)t0=now;var sec=(now-t0)/1000;
 document.querySelectorAll('.bl').forEach(function(el,i){if(el.offsetParent===null)return;var x=Math.sin(sec/(6+i%4*1.3)+i*2)*26,y=Math.cos(sec/(7+i%3*1.1)+i*1.7)*20,s=1+0.1*Math.sin(sec/(5+i%5)+i);el.style.transform='translate('+x+'px,'+y+'px) scale('+s+')';});
 document.querySelectorAll('.trk').forEach(function(el){if(el.offsetParent===null)return;var dur=parseFloat(el.getAttribute('data-dur'))||34,off=parseFloat(el.getAttribute('data-off'))||0;var p=(((sec+off)/dur)%1+1)%1;el.style.transform='translate3d('+(-50+p*50)+'%,0,0)';});
 document.querySelectorAll('.gw').forEach(function(el,i){if(el.offsetParent===null)return;el.style.transform='translateY('+(Math.sin(sec*1.4+i*1.1)*5)+'px)';});
 var core=document.querySelector('.core');if(core&&core.offsetParent!==null){var ph=(sec%3)/3;core.style.boxShadow='0 18px 36px rgba(39,70,251,.38),0 0 0 '+(ph*16)+'px rgba(39,70,251,'+(0.3*(1-ph))+'),inset 0 0 0 1px #fff,inset 0 -6px 10px rgba(39,70,251,.14)';}
 document.querySelectorAll('.sh').forEach(function(el){if(el.offsetParent===null)return;var dx=parseFloat(el.getAttribute('data-dx'))||0,dy=parseFloat(el.getAttribute('data-dy'))||0,r=parseFloat(el.getAttribute('data-r'))||0,d=parseFloat(el.getAttribute('data-d'))||0;var p=(((sec+d)/6)%1+1)%1;var e=1-Math.pow(1-Math.min(1,p/0.8),3);var sc=0.55+0.45*e;var op=p<0.08?p/0.08:(p>0.72?Math.max(0,(1-p)/0.28):1);var bl=p<0.3?9*(1-p/0.3):(p>0.7?((p-0.7)/0.3)*8:0);el.style.transform='translate('+(dx*e)+'px,'+(dy*e)+'px) scale('+sc+') rotate('+(r*e)+'deg)';el.style.opacity=op;el.style.filter='blur('+bl+'px)';});
 requestAnimationFrame(frame);
}
if(!reduce){requestAnimationFrame(frame);}
else{document.querySelectorAll('.trk').forEach(function(el){el.style.transform='translate3d(-25%,0,0)';});document.querySelectorAll('.sh').forEach(function(el){el.style.opacity='.9';el.style.transform='translate('+el.getAttribute('data-dx')+'px,'+el.getAttribute('data-dy')+'px)';});}
document.getElementById('df').addEventListener('submit',function(e){e.preventDefault();document.getElementById('dok').classList.add('on');});
revealCheck();wordFill();
setTimeout(revealCheck,300);
})();
"""
