from base import *
import json

NAMES_JS = json.dumps(PUPILS)

# ---------------- Teacher home ----------------
def teacher_home():
    css = (".hero{overflow:hidden;padding:26px 28px!important;display:flex!important;flex-direction:column;justify-content:space-between;background:#2746fb;"
           "background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:44px 44px}"
           ".hero::before{content:'';position:absolute;right:-120px;top:-140px;width:420px;height:420px;border-radius:50%;background:radial-gradient(closest-side,rgba(239,188,44,.5),rgba(239,188,44,0));animation:drift 14s ease-in-out infinite}"
           ".hero>*{position:relative}"
           ".glass{border-radius:14px;background:linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,.1));box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 18px 40px -18px rgba(13,19,48,.6);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);padding:14px 18px;display:grid;grid-template-columns:repeat(3,auto) minmax(0,1fr);gap:26px;align-items:center}"
           ".glass b{display:block;font-family:'DM Sans',sans-serif;font-weight:800;font-size:28px;line-height:30px;letter-spacing:-.04em}.glass span{font-size:12px;opacity:.85}"
           ".ls{display:grid;grid-template-columns:54px 4px minmax(0,1fr) auto;gap:12px;align-items:center;padding:0 16px;flex:1;min-height:0;border-top:1px solid #e6ebf7;text-decoration:none;color:#0d1330;transition:background .5s cubic-bezier(.16,1,.3,1)}"
           "a.ls:hover{background:#efbc2c}.ls time{font-weight:700;font-size:14px;font-variant-numeric:tabular-nums}.ls i{align-self:stretch;margin:9px 0;background:#d9e0f2}.ls.nx i{background:#2746fb}.ls.dn{color:#5b6670}"
           ".qa{display:flex!important;align-items:center;gap:12px}.qa b{display:block;font-size:14px;font-weight:600}.qa span.sub{display:block;font-size:12px;line-height:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
           "@keyframes drift{0%,100%{transform:translate(0,0)}50%{transform:translate(-50px,40px)}}")
    week = linechart([25, 26, 24, 25, 25], lo=20, hi=26, ticks=(20, 23, 26), labels=['Tue 10', 'Wed 11', 'Thu 12', 'Fri 13', 'Mon 16'], unit='', last_label='25',
                    aria='Pupils present out of 26 on the last five school days: 25, 26, 24, 25, 25')
    lesson = lambda t, per, what, room, cls, tag, href: ('<a class="ls ' + cls + '" href="' + href + '.dc.html"><time>' + t + '</time><i></i><div><b class="nm" style="font-size:14px">' + what + '</b><div class="sub" style="font-size:12px;line-height:15px">' + per + ' &middot; ' + room + '</div></div>' + tag + '</a>')
    HOME_CSS = (".ua,.ub{animation:uin .6s cubic-bezier(.16,1,.3,1) both}.ub{animation-name:uin2}"
            "@keyframes uin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}@keyframes uin2{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
            ".udots{display:flex;gap:5px;margin-top:8px}.udots i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.35)}.udots i.on{background:#fff;width:16px;border-radius:3px}"
            "@media (prefers-reduced-motion:reduce){.ua,.ub{animation:none}}")
    HOME_LOGIC = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={i:0};"
      "this.U=[['Absent:','Fatima Abubakar, second day in a row.'],['Late:','Tunde Ibrahim, 08:22 at the gate.'],['Due Friday:','English CA 2 scores, 12 of 26 still to enter.'],['From admin:','English, JSS 1A added to Friday, Period 2.'],['Report cards:','3 of 26 approved so far.']];"
      "this._rootRef=(el)=>{if(el&&!this._t){this._t=setInterval(()=>this.setState({i:(this.state.i+1)%this.U.length}),7000);}};}\n"
      "componentWillUnmount(){if(this._t)clearInterval(this._t);this._t=0;}\n"
      "renderVals(){const i=this.state.i;const u=this.U[i];return {rootRef:this._rootRef,u:{k:u[0],t:u[1]},ucls:i%2?'ub':'ua',dots:this.U.map((x,j)=>({c:j===i?'on':''}))};}\n}")
    qa = lambda href, icon, tone, t, s: '<a class="c qa" href="' + href + '.dc.html">' + sq(icon, tone + ' lg', 19) + '<div style="min-width:0"><b>' + t + '</b><span class="sub">' + s + '</span></div></a>'
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:minmax(0,1.08fr) minmax(0,1fr) 72px">'
      '<div class="c bl hero" style="grid-column:1/8;grid-row:1/3">'
        '<div><div style="display:flex;align-items:center;gap:10px"><span class="lb">YOUR REGISTER TODAY</span><span class="tag t-y">NOT MARKED YET</span></div>'
        '<div class="big" style="font-size:92px;line-height:88px;margin-top:14px;letter-spacing:-.055em">JSS 1A</div><div style="font-size:17px;margin-top:10px;opacity:.92">26 pupils &middot; Tuesday ' + TODAY + '</div>'
        '<div style="display:flex;gap:10px;margin-top:22px"><a class="btn y lg" href="Attendance.dc.html">' + ic('check', 20) + 'Take register</a><a class="btn gh w lg" href="TPupils.dc.html">See pupils</a></div></div>'
        '<div class="glass"><div><span>YESTERDAY</span><b>24</b><span>on time</span></div><div><span>&nbsp;</span><b>1</b><span>absent</span></div><div><span>&nbsp;</span><b>1</b><span>late</span></div>'
        '<div ref="{{rootRef}}" aria-live="polite" style="font-size:13px;line-height:19px;border-left:1px solid rgba(255,255,255,.35);padding-left:20px;min-width:0;flex:1"><div class="{{ucls}}"><b style="display:inline;font:600 13px \'Space Grotesk\',sans-serif;letter-spacing:0">{{u.k}}</b> {{u.t}}</div><div class="udots" aria-hidden="true"><sc-for list="{{dots}}" as="d"><i class="{{d.c}}"></i></sc-for></div></div></div></div>'
      '<a class="c" href="TStats.dc.html" style="grid-column:8/13;display:flex;flex-direction:column;justify-content:space-between;gap:8px"><div style="display:flex;justify-content:space-between;align-items:flex-start"><div><div class="lb">IN SCHOOL, LAST 5 SCHOOL DAYS</div>'
        '<div style="display:flex;align-items:baseline;gap:10px;margin-top:4px"><span class="big x">96%</span><span class="sub">in school, of 26 pupils</span></div></div><span class="tl">Class stats &rarr;</span></div>' + week + '</a>'
      '<div class="c" style="grid-column:8/13;padding:0;display:flex;flex-direction:column"><div style="display:flex;justify-content:space-between;align-items:center;padding:12px 16px 10px"><span class="lb">YOUR LESSONS TODAY</span><a class="tl" href="TTimetable.dc.html">Timetable &rarr;</a></div>'
        + lesson('08:00', 'Register', 'JSS 1A register', 'Room 4', '', '<span class="tag t-y">Open</span>', 'Attendance')
        + lesson('08:40', 'Period 1', 'English &middot; JSS 1A', 'Room 4', '', '', 'TTimetable')
        + lesson('10:20', 'Period 3', 'English &middot; JSS 2B', 'Room 12', 'nx', '<span class="tag t-b">Next lesson</span>', 'TTimetable')
        + lesson('13:00', 'Period 6', 'English &middot; JSS 1A', 'Room 4', '', '', 'TTimetable') + '</div>'
      + '<div class="qstrip" style="grid-column:1/13;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;background:transparent">'
      + qa('TGrades', 'grade', '', 'Enter grades', 'English CA 2: 14 of 26 in, due Fri 20/11')
      + qa('TExamEditor', 'file', 'n', 'Continue exam draft', 'English first term exam, 5 questions')
      + qa('TReports', 'card', 'gr', 'Report cards', 'Ready when all scores are in')
      + qa('TNotes', 'bell', 'gd', '3 new notes', 'Latest from admin at 07:55')
      + '</div></div>')
    screen('TeacherHome', 'teacher', 'TeacherHome', DATE, 'Good morning, Mrs Okonkwo.', '<a class="btn gh" href="TTimetable.dc.html">Timetable</a><a class="btn" href="Attendance.dc.html">' + ic('check', 16) + 'Take register</a>', body, logic=HOME_LOGIC, css=css + HOME_CSS, title='Termy teacher home')

# ---------------- Attendance ----------------
ATT_CSS = (".cnt{display:grid;grid-template-columns:repeat(4,96px);gap:2px;background:#d9e0f2;border:2px solid #d9e0f2}"
  ".cnt>div{background:#fcfdff;padding:6px 12px 7px;border-top:4px solid #0a7a4b}.cnt .big{font-size:26px;line-height:28px;font-variant-numeric:tabular-nums}"
  ".rg{display:grid;grid-auto-flow:column;grid-template-rows:repeat(13,minmax(0,1fr));grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:2px;background:#d9e0f2;flex:1;min-height:0}"
  ".rw{background:#fcfdff;display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:center;padding:0 12px 0 10px;min-height:34px;box-shadow:inset 0 -1px 0 #e6ebf7,inset 4px 0 0 #d9e0f2;transition:background .5s cubic-bezier(.16,1,.3,1),box-shadow .5s}"
  ".rw:hover{background:#f3f6fd}.rw.P{box-shadow:inset 0 -1px 0 #e6ebf7,inset 4px 0 0 #0a7a4b}.rw.A{box-shadow:inset 0 -1px 0 #f1cfcc,inset 4px 0 0 #b3261e;background:#fdf1f0}.rw.L{box-shadow:inset 0 -1px 0 #f1e2ae,inset 4px 0 0 #efbc2c;background:#fffaea}"
  ".rw .no{font-size:12px;color:#5b6670;text-align:right;font-variant-numeric:tabular-nums}.rw .nm{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".mk{height:28px;width:74px;border:0;font-size:12px;font-weight:700;background:#fcfdff;color:#0d1330;box-shadow:inset 0 0 0 2px #d9e0f2;margin-left:4px;transition:background .4s cubic-bezier(.16,1,.3,1),color .4s,box-shadow .4s,transform .3s cubic-bezier(.16,1,.3,1)}"
  ".mk:hover{box-shadow:inset 0 0 0 2px #0d1330}.mk:active{transform:scale(.96)}"
  ".mk.oP{background:#0a7a4b;color:#fff;box-shadow:none}.mk.oA{background:#b3261e;color:#fff;box-shadow:none}.mk.oL{background:#efbc2c;color:#0d1330;box-shadow:none}"
  # one roomy column that scrolls instead of two cramped columns (Jojo 04/12)
  ".rg{grid-auto-flow:row!important;grid-template-rows:none!important;grid-template-columns:minmax(0,1fr)!important;grid-auto-rows:56px;overflow-y:auto;scrollbar-width:thin;scroll-behavior:smooth;background:#fff!important}"
  ".rw{min-height:56px;padding:0 18px 0 14px;grid-template-columns:28px minmax(0,1fr) auto;box-shadow:inset 0 -1px 0 #eef1f8}"
  ".rw .nm{font-size:15px;font-weight:500}.rw .no{font-size:13px}"
  ".mk{height:38px;width:96px;border-radius:999px!important;font-size:13px;margin-left:6px}"
  # count cards: no grey frame or top stripes, tinted by status (Jojo 04/12)
  ".cnt{gap:8px!important;background:transparent!important;border:0!important}"
  ".cnt>div{border:1px solid transparent!important;border-top-width:1px!important;border-radius:14px;padding:8px 14px 9px!important}"
  ".cnt>div:nth-child(1){background:#ecfdf3;border-color:#c9f0d9!important}.cnt>div:nth-child(1) .big{color:#0a7a4b}"
  ".cnt>div:nth-child(2){background:#fef1f0;border-color:#f8cfcb!important}.cnt>div:nth-child(2) .big{color:#b3261e}"
  ".cnt>div:nth-child(3){background:#fff8e6;border-color:#f6e2a8!important}.cnt>div:nth-child(3) .big{color:#8a6300}"
  ".cnt>div:nth-child(4){background:#f4f4f5;border-color:#e4e4e7!important}.cnt>div:nth-child(4) .big{color:#3f3f46}"
  ".cnt .lb{color:#3d4256!important}"
  # no borders or shadows on the count cards (Jojo 14/12)
  ".cnt>div{border:0!important;box-shadow:none!important}")

def attendance():
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={marks:{},saved:false,f:'all'};this.names=__N__;}\n"
      "setMark(i,m){const cur=this.state.marks[i];const marks={...this.state.marks};if(cur===m){delete marks[i];}else{marks[i]=m;}this.setState({marks,saved:false});}\n"
      "renderVals(){const marks=this.state.marks;const f=this.state.f;const N=this.names.length;"
      "const all=this.names.map((name,i)=>{const m=marks[i]||'';return {i,no:i+1,name,m,row:'rw '+m,cP:'mk'+(m==='P'?' oP':''),cA:'mk'+(m==='A'?' oA':''),cL:'mk'+(m==='L'?' oL':''),pP:m==='P'?'true':'false',pA:m==='A'?'true':'false',pL:m==='L'?'true':'false',setP:()=>this.setMark(i,'P'),setA:()=>this.setMark(i,'A'),setL:()=>this.setMark(i,'L')};});"
      "const n=k=>all.filter(p=>p.m===k).length;const nP=n('P'),nA=n('A'),nL=n('L'),nU=N-nP-nA-nL;const done=N-nU;"
      "const pupils=all.filter(p=>f==='all'||(f==='todo'&&!p.m)||(f==='out'&&(p.m==='A'||p.m==='L')));"
      "const tabs=[['all','Whole class',N],['todo','Not marked',nU],['out','Absent or late',nA+nL]].map(([k,x,c])=>({x,c,cls:k===f?'tab on':'tab',go:()=>this.setState({f:k})}));"
      "const cant=nU>0||this.state.saved;const none=pupils.length===0;"
      "return {pupils,tabs,nP,nA,nL,nU,done,N,w:'width:'+Math.round(done*100/N)+'%',saved:this.state.saved,none,some:!none,emptyMsg:f==='todo'?'Everyone is marked.':'Nobody is absent or late.',"
      "saveLabel:this.state.saved?'Register saved':(nU>0?'Mark '+nU+' more to save':'Save register'),cant,"
      "hint:nU===N?'Fastest way: press Mark all present, then change only the pupils who are absent or late.':(nU>0?nU+' still to mark. Click a mark again to clear it.':'Everyone is marked. Check the counts, then save.'),"
      "markAll:()=>{const m={};this.names.forEach((_,i)=>{m[i]=marks[i]||'P';});this.setState({marks:m,saved:false});},clear:()=>this.setState({marks:{},saved:false}),save:()=>this.setState({saved:true}),editAgain:()=>this.setState({saved:false}),showAll:()=>this.setState({f:'all'})};}\n}").replace('__N__', NAMES_JS)
    stat = lambda lab, v, col: '<div style="border-top-color:' + col + '"><div class="lb">' + lab + '</div><div class="big">{{' + v + '}}</div></div>'
    body = ('<sc-if value="{{saved}}" hint-placeholder-val="{{ false }}"><div class="banner ok" role="status">' + ic('tick', 20, 3) + '<span style="font-size:15px;font-weight:600">Register saved at 08:12. {{nP}} present, {{nA}} absent, {{nL}} late. You can edit it until the end of today.</span>'
      '<div class="acts"><button type="button" class="btn gh w sm" onClick="{{editAgain}}">Edit register</button><a class="btn sm" href="TeacherHome.dc.html" style="background:#fcfdff;color:#0a7a4b;box-shadow:none">Back to today</a></div></div></sc-if>'
      '<div class="card" style="flex:1;min-height:0;display:flex;flex-direction:column">'
      '<div class="ch" style="padding:0 12px;height:50px"><div class="tabs"><sc-for list="{{tabs}}" as="t" hint-placeholder-count="3"><button type="button" class="{{t.cls}}" onClick="{{t.go}}">{{t.x}} <b>{{t.c}}</b></button></sc-for></div>'
      '<div class="acts"><button type="button" class="tl" onClick="{{clear}}" style="background:none;border:0;padding:0 8px;height:36px">Clear all</button><button type="button" class="btn bk sm" style="height:36px" onClick="{{markAll}}">' + ic('tick', 16, 3) + 'Mark all present</button></div></div>'
      '<sc-if value="{{some}}" hint-placeholder-val="{{ true }}"><div class="rg scr"><sc-for list="{{pupils}}" as="p" hint-placeholder-count="8"><div class="{{p.row}}">'
      '<span class="no">{{p.no}}</span><span class="nm">{{p.name}}</span>'
      '<div role="group" aria-label="Mark for {{p.name}}"><button type="button" class="{{p.cP}}" aria-pressed="{{p.pP}}" onClick="{{p.setP}}">Present</button><button type="button" class="{{p.cA}}" aria-pressed="{{p.pA}}" onClick="{{p.setA}}">Absent</button><button type="button" class="{{p.cL}}" aria-pressed="{{p.pL}}" onClick="{{p.setL}}">Late</button></div>'
      '</div></sc-for></div></sc-if>'
      '<sc-if value="{{none}}" hint-placeholder-val="{{ false }}"><div style="flex:1;display:flex;align-items:center;justify-content:center"><div class="empty">' + sq('tick', 'gr xl', 26) + '<h3>{{emptyMsg}}</h3><p>Nothing to show in this view.</p><div class="acts" style="margin-top:6px"><button type="button" class="btn gh sm" onClick="{{showAll}}">Show whole class</button></div></div></div></sc-if>'
      '</div>'
      '<div style="flex:none;display:flex;align-items:center;gap:18px"><div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;margin-bottom:6px"><span class="sub">{{hint}}</span><b style="font-size:13px;font-variant-numeric:tabular-nums;white-space:nowrap">{{done}} of {{N}} marked</b></div><div class="bar th g1"><i style="{{w}}"></i></div></div>'
      '<button type="button" class="btn lg" style="min-width:240px" onClick="{{save}}" disabled="{{cant}}">{{saveLabel}}</button></div>')
    acts = '<div class="cnt" aria-live="polite">' + stat('PRESENT', 'nP', '#0a7a4b') + stat('ABSENT', 'nA', '#b3261e') + stat('LATE', 'nL', '#efbc2c') + stat('NOT MARKED', 'nU', '#aab3c8') + '</div>'
    screen('Attendance', 'teacher', 'Attendance', 'TAKE REGISTER <i>/</i> TUESDAY ' + TODAY, 'JSS 1A <span style="color:#5b6670;font-weight:700">&middot; 26 pupils</span>', acts, body, logic, css=ATT_CSS, title='Termy take attendance')

# ---------------- Pupils ----------------
def pupils():
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={q:'',f:'all'};this.names=__N__;this.att=__A__;}\n"
      "renderVals(){const q=this.state.q.trim().toLowerCase();const f=this.state.f;const all=this.names.map((n,i)=>{const att=this.att[i];const avg=48+((i*13)%42);const pr=n.split(' ');"
      "return {no:i+1,name:n,ini:pr[0][0]+pr[1][0],reg:'JSS1A/'+String(i+1).padStart(3,'0'),att:att+'%',aw:'width:'+att+'%',bc:att<88?'bar th r1':(att<93?'bar th y1':'bar th g1'),avg,tag:att<88?'tag t-r':(att<93?'tag t-ys':'tag t-gs'),tl:att<88?'Watch':(att<93?'Fair':'Good'),w:att<88};});"
      "const rows=all.filter(r=>r.name.toLowerCase().includes(q)&&(f==='all'||r.w));const nW=all.filter(r=>r.w).length;"
      "const tabs=[['all','All pupils',all.length],['w','Watch list',nW]].map(([k,x,c])=>({x,c,cls:k===f?'tab on':'tab',go:()=>this.setState({f:k})}));"
      "return {rows,tabs,q:this.state.q,count:rows.length,none:rows.length===0,some:rows.length>0,onQ:(e)=>this.setState({q:e.target.value}),reset:()=>this.setState({q:'',f:'all'})};}\n}").replace('__N__', NAMES_JS).replace('__A__', json.dumps(P_ATT))
    body = ('<div style="display:flex;gap:12px;flex:none;align-items:center"><div class="srch" style="width:320px">' + ic('search', 16) + '<input class="in" placeholder="Search by name" value="{{q}}" onInput="{{onQ}}" aria-label="Search pupils"></div>'
      '<div class="tabs"><sc-for list="{{tabs}}" as="t" hint-placeholder-count="2"><button type="button" class="{{t.cls}}" onClick="{{t.go}}">{{t.x}} <b>{{t.c}}</b></button></sc-for></div>'
      '<span class="sub" style="margin-left:auto">Showing {{count}} of 26 &middot; Watch means attendance below 88% this term</span></div>'
      '<div class="card scr" style="flex:1;display:flex;flex-direction:column"><sc-if value="{{some}}" hint-placeholder-val="{{ true }}"><div class="tb" style="--cols:56px minmax(0,1.5fr) 130px 240px 150px 110px 150px"><div class="tr hdr"><span class="n">NO.</span><span>PUPIL</span><span>REG NO.</span><span>ATTENDANCE THIS TERM</span><span class="n">AVERAGE SCORE</span><span>STATUS</span><span></span></div>'
      '<sc-for list="{{rows}}" as="r" hint-placeholder-count="5"><div class="tr"><span class="n q">{{r.no}}</span><div class="pp"><span class="av t">{{r.ini}}</span><a class="nm" href="TPupil.dc.html">{{r.name}}</a></div><span class="q">{{r.reg}}</span>'
      '<div style="display:flex;align-items:center;gap:10px"><b style="width:38px;font-variant-numeric:tabular-nums">{{r.att}}</b><div class="{{r.bc}}" style="flex:1"><i style="{{r.aw}}"></i></div></div><span class="n">{{r.avg}}</span><span><span class="{{r.tag}}">{{r.tl}}</span></span><span style="text-align:right"><a href="TPupil.dc.html">Open profile &rarr;</a></span></div></sc-for></div></sc-if>'
      '<sc-if value="{{none}}" hint-placeholder-val="{{ false }}"><div style="flex:1;display:flex;align-items:center;justify-content:center">' + empty('search', 'No pupil matches that name', 'Check the spelling, or clear the search to see all 26 pupils in JSS 1A.', '<button type="button" class="btn gh sm" onClick="{{reset}}">Clear search</button>') + '</div></sc-if></div>')
    screen('TPupils', 'teacher', 'TPupils', 'JSS 1A <i>/</i> 26 PUPILS', 'Your pupils', '<a class="btn gh" href="TImport.dc.html">' + ic('sheet', 16) + 'Import from Excel</a><a class="btn" href="TImport.dc.html">' + ic('plus', 16) + 'Add pupil</a>', body, logic, title='Termy pupils')

# ---------------- Grades ----------------
GR_CSS = (".sc{height:32px;width:64px;text-align:center;border:2px solid #d9e0f2;background:#fcfdff;font-size:14px;font-weight:600;font-variant-numeric:tabular-nums;transition:border-color .4s cubic-bezier(.16,1,.3,1),background .4s}"
  ".sc:hover{border-color:#0d1330}.sc:focus{border-color:#2746fb;background:#fff}.sc.mt{background:#fff9e3;border-color:#efbc2c}"
  ".sm4{display:grid;grid-template-columns:repeat(4,auto);gap:2px;background:#d9e0f2;border:2px solid #d9e0f2}.sm4>div{background:#fcfdff;padding:5px 14px 6px;min-width:104px}.sm4 b{font-family:'DM Sans',sans-serif;font-weight:800;font-size:22px;letter-spacing:-.04em;line-height:24px;display:block}"
  # narrower cards, text 1px smaller (Jojo 14/12)
  ".sc{width:52px;font-size:13px}.tb .tr{font-size:13px}.tb .nm{font-size:14px}.sm4>div{min-width:88px;padding:5px 12px 6px}.sm4 b{font-size:21px}"
  # table card square on every corner (Jojo 14/12)
  ".card.scr,.card{border-radius:0!important}")

def grades():
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={subj:0,cls:0,sc:{},toast:''};this.names0=__N__;this.subjects=['English','Mathematics','Basic Science','Civic Education','Social Studies','Agricultural Science','Computer Studies','Yoruba'];this.classes=[['JSS 1A','Your class · 26'],['JSS 1B','English · 26'],['JSS 2A','English · 26']];}\nget names(){const k=this.state.cls*7;const n=this.names0;return n.map((_,i)=>n[(i+k)%n.length]);}\n" + TOAST_JS + "\n" + DD_JS + "\n"
      "base(i,s,k){if(s===0&&k==='b'&&i>=14)return '';return k==='a'?8+((i*7+s)%12):(k==='b'?9+((i*5+s*3)%11):28+((i*11+s*5)%30));}\n"
      "val(i,k){const s=this.state.subj+this.state.cls*3;const key=this.state.cls+'-'+this.state.subj+'-'+i+'-'+k;return key in this.state.sc?this.state.sc[key]:this.base(i,s,k);}\n"
      "setV(i,k,v,max){let n=parseInt(v,10);if(v===''||isNaN(n))n='';else n=Math.max(0,Math.min(max,n));this.setState({sc:{...this.state.sc,[this.state.cls+'-'+this.state.subj+'-'+i+'-'+k]:n}});}\n"
      "gr(t){return t>=70?['A','tag t-g']:t>=60?['B','tag t-gs']:t>=50?['C','tag t-b']:t>=45?['D','tag t-ys']:t>=40?['E','tag t-ys']:['F','tag t-r'];}\n"
      "renderVals(){const rows=this.names.map((n,i)=>{const a=this.val(i,'a'),b=this.val(i,'b'),c=this.val(i,'c');const full=a!==''&&b!==''&&c!=='';const t=full?a+b+c:null;const g=full?this.gr(t):['To enter','tag t-n'];"
      "return {no:i+1,name:n,a,b,c,full,t:full?t:'\\u2013',tw:'width:'+(full?t:0)+'%',g:g[0],gc:g[1],ca:a===''?'sc mt':'sc',cb:b===''?'sc mt':'sc',cc:c===''?'sc mt':'sc',onA:e=>this.setV(i,'a',e.target.value,20),onB:e=>this.setV(i,'b',e.target.value,20),onC:e=>this.setV(i,'c',e.target.value,60)};});"
      "const done=rows.filter(r=>r.full);const tot=done.map(r=>r.t);const avg=tot.length?Math.round(tot.reduce((s,x)=>s+x,0)/tot.length):0;const hi=tot.length?Math.max(...tot):0;const fail=tot.filter(x=>x<40).length;const left=rows.length-done.length;"
      "const dd=Object.assign({},this.ddv('subj',this.subjects.map(x=>[x,'']),this.state.subj,i=>this.setState({subj:i})),this.ddv('cls',this.classes,this.state.cls,i=>this.setState({cls:i})));"
      "return {...dd,rows,avg,hi,fail,nDone:done.length,left,hasLeft:left>0,allIn:left===0,subj:this.subjects[this.state.subj],toast:this.state.toast,save:()=>this.flash(left>0?'Saved. '+left+' pupils still need a score.':'All 26 scores saved. Report cards are ready.')};}\n}").replace('__N__', NAMES_JS)
    inp = lambda k, lab, mx: '<span class="ov"><input class="{{r.c' + k + '}}" inputMode="numeric" maxLength="2" value="{{r.' + k + '}}" onInput="{{r.on' + k.upper() + '}}" aria-label="' + lab + ' out of ' + mx + ' for {{r.name}}"></span>'
    body = ('<div style="display:flex;gap:12px;flex:none;align-items:center;justify-content:space-between"><div class="ddrow">' + dropdown('cls', 'Class', 'Classes you teach', align='left', width=250) + dropdown('subj', 'Subject', 'Subjects', align='left', width=230) + '</div>'
      '<div class="sm4"><div><span class="lb">ENTERED</span><b>{{nDone}} / 26</b></div><div><span class="lb">CLASS AVERAGE</span><b>{{avg}}</b></div><div><span class="lb">HIGHEST</span><b>{{hi}}</b></div><div><span class="lb">BELOW 40</span><b>{{fail}}</b></div></div></div>'
      '<div class="card" style="flex:1;min-height:0;display:flex;flex-direction:column"><div class="scr" style="flex:1"><div class="tb" style="--cols:56px minmax(0,1fr) 94px 94px 94px 230px 130px"><div class="tr hdr"><span class="n">NO.</span><span>PUPIL</span><span>CA 1 / 20</span><span>CA 2 / 20</span><span>EXAM / 60</span><span>TOTAL / 100</span><span>GRADE</span></div>'
      '<sc-for list="{{rows}}" as="r" hint-placeholder-count="5"><div class="tr" style="min-height:42px"><span class="n q">{{r.no}}</span><span class="nm">{{r.name}}</span>'
      + inp('a', 'CA 1', '20') + inp('b', 'CA 2', '20') + inp('c', 'Exam', '60') +
      '<div style="display:flex;align-items:center;gap:10px"><b style="width:26px;text-align:right;font-variant-numeric:tabular-nums">{{r.t}}</b><div class="bar th" style="flex:1"><i style="{{r.tw}}"></i></div></div><span><span class="{{r.gc}}">{{r.g}}</span></span></div></sc-for></div></div>'
      '<div style="flex:none;display:flex;align-items:center;justify-content:space-between;gap:14px;padding:0 14px;height:42px;border-top:2px solid #d9e0f2;background:#f3f6fd"><span class="sub"><b style="color:#0d1330">Grade key</b> &nbsp; A 70+ &nbsp;&middot;&nbsp; B 60 to 69 &nbsp;&middot;&nbsp; C 50 to 59 &nbsp;&middot;&nbsp; D 45 to 49 &nbsp;&middot;&nbsp; E 40 to 44 &nbsp;&middot;&nbsp; F below 40</span>'
      '<sc-if value="{{hasLeft}}" hint-placeholder-val="{{ true }}"><span class="tag t-ys"><span>{{left}} pupils still need a score. Gold boxes are empty.</span></span></sc-if><sc-if value="{{allIn}}" hint-placeholder-val="{{ false }}"><span class="tag t-gs"><span>All {{subj}} scores are in.</span></span></sc-if></div></div>' + TOAST)
    screen('TGrades', 'teacher', 'TGrades', 'JSS 1A <i>/</i> FIRST TERM 2026/2027', 'Enter grades', '<a class="btn gh" href="TImport.dc.html">' + ic('sheet', 16) + 'Upload from Excel</a><a class="btn gh" href="TReports.dc.html">Report cards</a><button type="button" class="btn" onClick="{{save}}">Save scores</button>', body, logic, css=GR_CSS, title='Termy grades')

# ---------------- Report cards ----------------
def reports():
    css = (".pl{width:100%;text-align:left;border:0;border-bottom:1px solid #e6ebf7;padding:0 14px;height:42px;display:flex;align-items:center;gap:10px;background:#fcfdff;color:#0d1330;transition:background .5s cubic-bezier(.16,1,.3,1),color .5s}"
           ".pl:hover{background:#efbc2c}.pl.on{background:#2746fb;color:#fff}.pl .nm{font-size:14px;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.pl span.q{font-size:12px;opacity:.7;width:20px;text-align:right;font-variant-numeric:tabular-nums}"
           ".pl i{width:8px;height:8px;background:#d9e0f2;flex:none}.pl i.ok{background:#0a7a4b}.pl.on i{box-shadow:0 0 0 2px rgba(255,255,255,.5)}")
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={sel:0,cls:0,term:0,notes:{},ok:{0:true,1:true,3:true},toast:''};this.names0=__N__;this.classes=[['JSS 1A','Your class · 26'],['JSS 1B','English only',true],['JSS 2A','English only',true]];this.terms=[['First term','2026/2027'],['Second term','Starts 11/01/2027',true],['Third term','Starts 26/04/2027',true]];this.att=__A__;this.subj=['English','Mathematics','Basic Science','Civic Education','Social Studies','Agricultural Science','Computer Studies','Yoruba'];}\nget names(){return this.names0;}\n" + TOAST_JS + "\n" + DD_JS + "\n"
      "gr(t){return t>=70?['A','tag t-g']:t>=60?['B','tag t-gs']:t>=50?['C','tag t-b']:t>=45?['D','tag t-ys']:t>=40?['E','tag t-ys']:['F','tag t-r'];}\n"
      "renderVals(){const s=this.state.sel;const ok=this.state.ok;const list=this.names.map((n,i)=>({n,no:i+1,cls:i===s?'pl on':'pl',dot:ok[i]?'ok':'',go:()=>this.setState({sel:i})}));"
      "const lines=this.subj.map((x,j)=>{const a=8+((s*7+j)%12),b=9+((s*5+j*3)%11),c=28+((s*11+j*5)%30);const t=a+b+c;const g=this.gr(t);return {x,a,b,c,t,g:g[0],gc:g[1]};});"
      "const tot=lines.reduce((q,l)=>q+l.t,0);const nOk=Object.keys(ok).filter(k=>ok[k]).length;const isOk=!!ok[s];const first=this.names[s].split(' ')[0];"
      "const dd=Object.assign({},this.ddv('cls',this.classes,this.state.cls,i=>this.setState({cls:i})),this.ddv('term',this.terms,this.state.term,i=>this.setState({term:i})));return {...dd,list,lines,name:this.names[s],reg:'JSS1A/'+String(s+1).padStart(3,'0'),tot,avg:Math.round(tot/lines.length),pos:1+this.names.filter((_,k)=>this.subj.reduce((q,x,j)=>q+8+((k*7+j)%12)+9+((k*5+j*3)%11)+28+((k*11+j*5)%30),0)>tot).length,att:this.att[s],nOk,toast:this.state.toast,note:this.state.notes[s]||'',onNote:e=>this.setState({notes:{...this.state.notes,[s]:e.target.value}}),"
      "isOk,notOk:!isOk,stc:isOk?'tag t-g':'tag t-n',stl:isOk?'Approved':'Draft',apl:isOk?'Approved':'Approve report card',"
      "print:()=>this.flash('Sent to print. Choose Save as PDF to keep a copy.'),approve:()=>{this.setState({ok:{...ok,[s]:true}});this.flash('Report card approved for '+first+'.');},undo:()=>this.setState({ok:{...ok,[s]:false}})};}\n}").replace('__N__', NAMES_JS).replace('__A__', json.dumps(P_ATT))
    body = ('<div style="flex:1;min-height:0;display:grid;grid-template-columns:268px minmax(0,1fr);gap:14px">'
      '<div class="card" style="display:flex;flex-direction:column;min-height:0"><div class="ch"><span class="lb">26 PUPILS</span><span class="sub" style="font-size:12px"><b style="color:#0a7a4b">{{nOk}}</b> approved</span></div>'
      '<div class="scr" style="flex:1"><sc-for list="{{list}}" as="p" hint-placeholder-count="6"><button type="button" class="{{p.cls}}" onClick="{{p.go}}"><span class="q">{{p.no}}</span><span class="nm">{{p.n}}</span><i class="{{p.dot}}"></i></button></sc-for></div></div>'
      '<div class="card" style="display:flex;flex-direction:column;min-height:0"><div style="padding:14px 20px;border-bottom:2px solid #d9e0f2;display:flex;justify-content:space-between;align-items:center;gap:16px;flex:none"><div style="min-width:0"><div class="lb">MODEL COLLEGE, IKEJA &middot; FIRST TERM 2026/2027 &middot; {{reg}}</div><div style="display:flex;align-items:center;gap:12px;margin-top:4px"><span class="big" style="font-size:28px;line-height:32px">{{name}}</span><span class="{{stc}}">{{stl}}</span></div></div>'
      '<div class="g" style="grid-template-columns:repeat(4,auto);flex:none"><div class="c" style="padding:6px 14px"><div class="lb">TOTAL</div><b style="font:800 20px \'DM Sans\',sans-serif;letter-spacing:-.03em">{{tot}}</b></div><div class="c" style="padding:6px 14px"><div class="lb">AVERAGE</div><b style="font:800 20px \'DM Sans\',sans-serif;letter-spacing:-.03em">{{avg}}</b></div><div class="c bl" style="padding:6px 14px"><div class="lb">POSITION</div><b style="font:800 20px \'DM Sans\',sans-serif;letter-spacing:-.03em">{{pos}} of 26</b></div><div class="c" style="padding:6px 14px"><div class="lb">ATTENDANCE</div><b style="font:800 20px \'DM Sans\',sans-serif;letter-spacing:-.03em">{{att}}%</b></div></div></div>'
      '<div class="scr" style="flex:1"><div class="tb" style="--cols:minmax(0,1fr) 110px 110px 110px 120px 110px"><div class="tr hdr"><span>SUBJECT</span><span class="n">CA 1 / 20</span><span class="n">CA 2 / 20</span><span class="n">EXAM / 60</span><span class="n">TOTAL / 100</span><span>GRADE</span></div><sc-for list="{{lines}}" as="l" hint-placeholder-count="4"><div class="tr" style="min-height:40px"><span class="nm">{{l.x}}</span><span class="n">{{l.a}}</span><span class="n">{{l.b}}</span><span class="n">{{l.c}}</span><span class="n" style="font-weight:700">{{l.t}}</span><span><span class="{{l.gc}}">{{l.g}}</span></span></div></sc-for></div></div>'
      '<div style="padding:12px 20px;border-top:2px solid #d9e0f2;display:flex;gap:10px;align-items:flex-end;flex:none;background:#f3f6fd"><div style="flex:1"><label class="fl" for="tc">CLASS TEACHER&rsquo;S COMMENT</label><input id="tc" class="in" placeholder="For example: A steady term. Keep reading every day." value="{{note}}" onInput="{{onNote}}"></div><button type="button" class="btn gh" onClick="{{print}}">' + ic('print', 16) + 'Print</button>'
      '<sc-if value="{{notOk}}" hint-placeholder-val="{{ true }}"><button type="button" class="btn" onClick="{{approve}}">Approve report card</button></sc-if><sc-if value="{{isOk}}" hint-placeholder-val="{{ false }}"><button type="button" class="btn gh" onClick="{{undo}}">Undo approval</button></sc-if></div></div></div>' + TOAST)
    screen('TReports', 'teacher', 'TReports', 'JSS 1A <i>/</i> FIRST TERM 2026/2027', 'Report cards', dropdown('cls', 'Class', 'Report cards for', width=250) + dropdown('term', 'Term', 'Terms', width=260) + '<a class="btn gh" href="TGrades.dc.html">Back to grades</a>', body, logic, css=css, title='Termy report cards')

# ---------------- Timetable ----------------
def timetable():
    css = (".tt{font-size:13px;display:flex!important;flex-direction:column;justify-content:center;padding:0 12px!important}.tt b{font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:14px}.tt span{font-size:12px;opacity:.85}"
           ".tt.fr{color:#aab3c8;background:#fcfdff}.tt.td{background:#f1f4ff}.tt.brk{background:#f3f6fd;color:#5b6670;flex-direction:row!important;align-items:center;justify-content:center;letter-spacing:.1em;font-size:11px;font-weight:700}"
           ".tt.rg{background:#0d1330;color:#fff}a.tt.rg:hover{background:#efbc2c;color:#0d1330}.tt.nx{box-shadow:inset 0 0 0 3px #efbc2c}"
           ".g.ttg a.tt.bl{align-items:flex-start!important;text-align:left}.g.ttg .tt.rg{background:#16181f!important;color:#fff!important}.g.ttg a.tt.rg:hover{background:#efbc2c!important;color:#0d1330!important}.tt .who{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:3px;max-width:100%}.tt .tav{display:inline-block;vertical-align:-4px;margin-right:5px;width:16px;height:16px;border-radius:50%;background:rgba(255,255,255,.25);color:#fff;font:700 8px/16px 'Space Grotesk',sans-serif;text-align:center;font-style:normal}"
           ".g.ttg{gap:1px!important;background:#e3e8f4!important;border:1px solid #e3e8f4!important;border-radius:12px;overflow:hidden;box-shadow:0 1px 2px rgba(13,19,48,.06)}.g.ttg>*{border:0!important;border-radius:0!important;box-shadow:none!important}.g.ttg>.tt.nx{box-shadow:inset 0 0 0 3px #efbc2c!important}")
    days = [('Mon', '16/11'), ('Tue', '17/11'), ('Wed', '18/11'), ('Thu', '19/11'), ('Fri', '20/11')]
    per = [('Register', '08:00'), ('Period 1', '08:40'), ('Period 2', '09:20'), ('Break', '10:00'), ('Period 3', '10:20'), ('Period 4', '11:00'), ('Period 5', '11:40'), ('Lunch', '12:20'), ('Period 6', '13:00'), ('Period 7', '13:40')]
    A, B = ('English', 'JSS 1A', 'Room 4'), ('English', 'JSS 2B', 'Room 12')
    # (period row, day) -> lesson
    mine = {(1, 0): A, (4, 0): B, (5, 0): A, (1, 1): A, (4, 1): B, (8, 1): A, (2, 2): B, (5, 2): A, (9, 2): A, (1, 3): A, (6, 3): B, (8, 3): B, (2, 4): A, (4, 4): B}
    t = '<div class="g ttg" style="flex:1;min-height:0;grid-template-columns:104px repeat(5,minmax(0,1fr));grid-template-rows:42px repeat(' + str(len(per)) + ',minmax(0,1fr))"><div class="c" style="padding:0"></div>'
    for i, (d, dt) in enumerate(days):
        t += '<div class="c' + (' bl' if i == 1 else '') + '" style="display:flex;align-items:center;justify-content:space-between;padding:0 12px"><b style="font-size:14px">' + d + ' ' + dt + '</b>' + ('<span class="tag t-y" style="height:20px;font-size:11px">TODAY</span>' if i == 1 else '') + '</div>'
    for r, (lab, tm) in enumerate(per):
        t += '<div class="c tt"><b style="font-family:inherit;font-size:13px">' + lab + '</b><span style="color:#5b6670">' + tm + '</span></div>'
        for d in range(5):
            if lab in ('Break', 'Lunch'):
                t += '<div class="c tt brk">' + lab.upper() + '</div>'
            elif lab == 'Register':
                t += '<a class="c tt rg" href="Attendance.dc.html"><b>JSS 1A register</b>' + ('<span>Not marked yet</span>' if d == 1 else ('<span>Marked 08:09</span>' if d == 0 else '<span>Room 4</span>')) + '</a>'
            elif (r, d) in mine:
                s, c, room = mine[(r, d)]
                nxt = (r, d) == (4, 1)
                t += '<a class="c bl tt' + (' nx' if nxt else '') + '" href="' + ('TGrades' if c == 'JSS 1A' else 'TExams') + '.dc.html"><b>' + s + ' &middot; ' + c + '</b><span class="who"><i class="tav">CO</i>Mrs C. Okonkwo &middot; ' + room + (' &middot; next' if nxt else '') + '</span></a>'
            else:
                t += '<div class="c tt fr' + (' td' if d == 1 else '') + '">Free</div>'
    t += '</div>'
    acts = '<div class="lgd" style="margin-right:8px"><span><i style="background:#0d1330"></i>Register</span><span><i style="background:#2746fb"></i>Your lessons</span><span><i style="background:#fcfdff;box-shadow:inset 0 0 0 2px #efbc2c"></i>Next</span></div><a class="btn gh" href="TNotes.dc.html">' + ic('msg', 16) + 'Ask admin to change</a>'
    screen('TTimetable', 'teacher', 'TTimetable', 'WEEK 9 <i>/</i> 16/11 TO 20/11/2026', 'Your timetable', acts, t, css=css, title='Termy timetable')

# ---------------- Class stats ----------------
def tstats():
    line = linechart([96, 95, 93, 96, 94, 92, 95, 93, 94], labels=['Wk 1', 'Wk 2', 'Wk 3', 'Wk 4', 'Wk 5', 'Wk 6', 'Wk 7', 'Wk 8', 'Wk 9'], aria='JSS 1A weekly attendance, weeks 1 to 9, between 92 and 96 percent, now 94 percent')
    watch = ''.join('<a href="TPupil.dc.html" class="c" style="display:flex;justify-content:space-between;align-items:center;padding:0 16px;flex:1;border-top:1px solid #e6ebf7"><span class="nm" style="font-size:14px">' + n + '</span><span class="tag t-r">' + a + '</span></a>' for n, a in [('Fatima Abubakar', '84%'), ('Ebere Nnamdi', '85%'), ('Segun Adeyemi', '86%')])
    dist = barchart([3, 6, 8, 4, 2, 3], ['A', 'B', 'C', 'D', 'E', 'F'], h=120, colors=['#2746fb'] * 5 + ['#b3261e'], aria='Grade spread: 3 A, 6 B, 8 C, 4 D, 2 E, 3 F')
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:auto minmax(0,1.1fr) minmax(0,1fr)">'
      + kpi('ATTENDANCE THIS TERM', '94%', 'Target is 92%', 'bl', icon='check') + kpi('CLASS AVERAGE', '66', 'out of 100, all subjects', icon='grade') + kpi('PASS RATE', '88%', '23 of 26 scored 40 or more', icon='tick') + kpi('PUPILS', '26', '14 girls, 12 boys', 'nv2', href='TPupils', icon='users') +
      '<div class="c" style="grid-column:1/3;display:flex;flex-direction:column"><div style="display:flex;justify-content:space-between;margin-bottom:12px"><span class="lb">ATTENDANCE BY WEEK, FIRST TERM</span><span class="sub" style="font-size:12px">Week 9 so far</span></div>' + line + '</div>'
      '<div class="c" style="grid-column:3/5;grid-row:2/4;display:flex;flex-direction:column"><div style="display:flex;justify-content:space-between;margin-bottom:12px"><span class="lb">SUBJECT AVERAGES, OUT OF 100</span><a class="tl" href="TGrades.dc.html">Open grades &rarr;</a></div>'
      + hbars([('Civic Education', 77), ('Basic Science', 72), ('Social Studies', 70), ('English', 68), ('Computer Studies', 66), ('Agricultural Science', 63), ('Mathematics', 61), ('Yoruba', 51)], warn=55)
      + '<div class="sp" style="flex:1"></div><div class="banner warn" style="animation:none;font-size:13px;padding:10px 12px">' + ic('alert', 18) + '<span><b>Yoruba is below the pass line of 55.</b> Eight pupils scored under 40 in CA 2.</span></div></div>'
      '<div class="c" style="display:flex;flex-direction:column;justify-content:space-between"><div class="lb">GRADE SPREAD, 26 PUPILS</div>' + dist + '</div>'
      '<div class="c" style="padding:0;display:flex;flex-direction:column"><div style="padding:14px 16px 10px;display:flex;justify-content:space-between"><span class="lb">LOW ATTENDANCE</span><a class="tl" href="TPupils.dc.html">All &rarr;</a></div>' + watch + '</div></div>')
    screen('TStats', 'teacher', 'TStats', 'JSS 1A <i>/</i> FIRST TERM 2026/2027', 'Class stats', '<a class="btn gh" href="TPupils.dc.html">Pupils</a><a class="btn gh" href="TReports.dc.html">Report cards</a>', body, title='Termy class stats')

# ---------------- Exams list ----------------
def exams():
    rows = [('English first term exam', 'English', 'JSS 1A', 5, 31, 'Draft', 't-ys', TODAY), ('Mathematics CA 2', 'Mathematics', 'JSS 1A', 20, 20, 'Live online', 't-g', '10/11/2026'),
            ('English CA 1', 'English', 'JSS 1A', 15, 20, 'Saved', 't-b', '29/09/2026'), ('Comprehension quiz', 'English', 'JSS 2B', 10, 20, 'Saved', 't-b', '22/09/2026'), ('Third term exam 2025/2026', 'English', 'JSS 2B', 25, 100, 'Saved', 't-b', '05/08/2026')]
    tr = ''.join('<tr class="r"><td><div class="pp">' + sq('file', 't', 14) + '<a class="nm" href="TExamEditor.dc.html">' + r[0] + '</a></div></td><td>' + r[1] + '</td><td>' + r[2] + '</td><td class="n">' + str(r[3]) + '</td><td class="n">' + str(r[4]) + '</td><td><span class="tag ' + r[6] + '">' + r[5] + '</span></td><td class="q">' + r[7] + '</td>'
                 '<td style="text-align:right"><a href="TExamEditor.dc.html">Edit</a> &nbsp;&nbsp; <a href="TExamPrint.dc.html">Print</a></td></tr>' for r in rows)
    body = ('<div class="g rise" style="grid-template-columns:repeat(4,minmax(0,1fr));flex:none">' + kpi('PAPERS SAVED', '5', '2 for JSS 2B', icon='file') + kpi('LIVE ONLINE', '1', 'Mathematics CA 2, JSS 1A', 'bl', icon='globe')
      + kpi('QUESTION BANK', '75', 'questions you can reuse', href='TExamEditor', icon='grade')
      + '<a class="c k nv2" href="TExamEditor.dc.html"><div class="kt"><span class="lb">START</span>' + sq('plus', 'gd', 14) + '</div><div><div class="big" style="font-size:26px;line-height:36px">New paper &rarr;</div><div class="sub" style="margin-top:2px">Objective, fill in and theory</div></div></a></div>'
      '<div class="card scr" style="flex:1"><table><thead><tr><th>PAPER</th><th>SUBJECT</th><th>CLASS</th><th class="n">QUESTIONS</th><th class="n">MARKS</th><th>STATUS</th><th>LAST EDITED</th><th></th></tr></thead><tbody>' + tr + '</tbody></table>'
      '<div style="padding:16px 18px;display:flex;align-items:center;gap:12px;color:#5b6670;font-size:13px">' + ic('pen', 16) + 'Every paper stays editable. Open one, change a question, save, and print again.</div></div>')
    screen('TExams', 'teacher', 'TExams', 'EXAMS AND TESTS', 'Exam papers', '<a class="btn" href="TExamEditor.dc.html">' + ic('plus', 16) + 'New exam paper</a>', body, title='Termy exam papers')

# ---------------- Exam editor ----------------
EX_CSS = (".qc{background:#fcfdff;border:2px solid #d9e0f2;border-left:6px solid #2746fb;padding:12px 14px;margin-bottom:10px;transition:border-color .5s cubic-bezier(.16,1,.3,1);animation:rise .7s cubic-bezier(.16,1,.3,1) both}"
  ".qc:hover{border-color:#0d1330}.qc.f{border-left-color:#efbc2c}.qc.t{border-left-color:#0d1330}"
  ".qn{font:800 20px 'DM Sans',sans-serif;letter-spacing:-.04em;width:38px}"
  ".ib{width:32px;height:32px;border:0;background:#fcfdff;box-shadow:inset 0 0 0 2px #d9e0f2;display:inline-flex;align-items:center;justify-content:center;padding:0;transition:background .4s cubic-bezier(.16,1,.3,1),box-shadow .4s,color .4s}.ib:hover{background:#efbc2c;box-shadow:none}.ib.d:hover{background:#b3261e;color:#fff}"
  ".op{display:flex;box-shadow:inset 0 0 0 2px #d9e0f2;background:#fcfdff;transition:box-shadow .4s cubic-bezier(.16,1,.3,1)}.op.ok{box-shadow:inset 0 0 0 2px #0a7a4b;background:#f1faf5}"
  ".op button{width:38px;height:38px;border:0;font-weight:700;font-size:14px;background:#e6ebf7;color:#0d1330;flex:none;transition:background .4s cubic-bezier(.16,1,.3,1),color .4s}.op button:hover{background:#efbc2c}.op.ok button{background:#0a7a4b;color:#fff}"
  ".op input{flex:1;min-width:0;height:38px;border:0;background:transparent;padding:0 10px;font-size:14px}.op span{align-self:center;padding-right:10px;font-size:11px;font-weight:700;letter-spacing:.06em;color:#0a7a4b;white-space:nowrap}"
  ".addq{flex:1;height:44px;border:2px dashed #aab3c8;background:transparent;font-weight:600;font-size:13px;display:flex;align-items:center;justify-content:center;gap:8px;transition:background .5s cubic-bezier(.16,1,.3,1),border-color .5s}.addq:hover{background:#efbc2c;border-color:#efbc2c;border-style:solid}"
  ".mix{display:flex;height:10px;gap:2px;margin-top:8px}.mix i{display:block;height:100%;min-width:3px;transition:flex .8s cubic-bezier(.16,1,.3,1)}")

def exam_editor():
    qs = [dict(t='o', x="Choose the word that is opposite in meaning to 'ancient'.", m=2, a='modern', b='old', c='large', d='weak', k='a'),
          dict(t='o', x='Which of these is a proper noun?', m=2, a='city', b='Lagos', c='river', d='school', k='b'),
          dict(t='f', x='She ____ to school every day.', m=2, a='', b='', c='', d='', k=''),
          dict(t='t', x='Write a letter to your friend telling him about your first term at school.', m=15, a='', b='', c='', d='', k=''),
          dict(t='t', x='Explain the difference between a simile and a metaphor, with one example each.', m=10, a='', b='', c='', d='', k='')]
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={title:'English first term exam',subj:'English',cls:'JSS 1A',mins:'90',qs:__Q__,online:false,savedAt:'',toast:''};}\n".replace('__Q__', json.dumps(qs)) + TOAST_JS + "\n"
      "upd(i,k,v){const qs=this.state.qs.map((q,j)=>j===i?{...q,[k]:v}:q);this.setState({qs,savedAt:''});}\n"
      "add(t){const q={t,x:'',m:t==='t'?10:2,a:'',b:'',c:'',d:'',k:t==='o'?'a':''};this.setState({qs:[...this.state.qs,q],savedAt:''});this.flash('Question '+(this.state.qs.length+1)+' added at the bottom.');}\n"
      "del(i){this.setState({qs:this.state.qs.filter((_,j)=>j!==i),savedAt:''});this.flash('Question removed.');}\n"
      "mv(i,d){const a=[...this.state.qs];const j=i+d;if(j<0||j>=a.length)return;[a[i],a[j]]=[a[j],a[i]];this.setState({qs:a,savedAt:''});}\n"
      "renderVals(){const L={o:'OBJECTIVE',f:'FILL IN THE GAP',t:'THEORY'};const TC={o:'tag t-b',f:'tag t-ys',t:'tag t-k'};const PH={o:'Type the question',f:'Type the sentence. Use ____ for the gap.',t:'Type the question or essay topic'};"
      "const qs=this.state.qs.map((q,i)=>{const o=k=>({cls:q.k===k?'op ok':'op',ok:q.k===k,set:()=>this.upd(i,'k',k)});const A=o('a'),B=o('b'),C=o('c'),D=o('d');return {n:i+1,type:L[q.t],tc:TC[q.t],card:'qc '+q.t,ph:PH[q.t],isO:q.t==='o',x:q.x,m:q.m,a:q.a,b:q.b,c:q.c,d:q.d,"
      "onX:e=>this.upd(i,'x',e.target.value),onM:e=>this.upd(i,'m',Math.max(0,Math.min(100,parseInt(e.target.value,10)||0))),onA:e=>this.upd(i,'a',e.target.value),onB:e=>this.upd(i,'b',e.target.value),onC:e=>this.upd(i,'c',e.target.value),onD:e=>this.upd(i,'d',e.target.value),"
      "cA:A.cls,cB:B.cls,cC:C.cls,cD:D.cls,okA:A.ok,okB:B.ok,okC:C.ok,okD:D.ok,sA:A.set,sB:B.set,sC:C.set,sD:D.set,del:()=>this.del(i),up:()=>this.mv(i,-1),down:()=>this.mv(i,1)};});"
      "const total=this.state.qs.reduce((s,q)=>s+(q.m||0),0);const cnt=t=>this.state.qs.filter(q=>q.t===t).length;const mk=t=>this.state.qs.filter(q=>q.t===t).reduce((s,q)=>s+(q.m||0),0);"
      "return {qs,total,nO:cnt('o'),nF:cnt('f'),nT:cnt('t'),mO:mk('o'),mF:mk('f'),mT:mk('t'),fO:'flex:'+Math.max(mk('o'),0.01)+';background:#2746fb',fF:'flex:'+Math.max(mk('f'),0.01)+';background:#efbc2c',fT:'flex:'+Math.max(mk('t'),0.01)+';background:#0d1330',count:qs.length,none:qs.length===0,"
      "title:this.state.title,subj:this.state.subj,cls:this.state.cls,mins:this.state.mins,onTitle:e=>this.setState({title:e.target.value,savedAt:''}),onSubj:e=>this.setState({subj:e.target.value,savedAt:''}),onCls:e=>this.setState({cls:e.target.value,savedAt:''}),onMins:e=>this.setState({mins:e.target.value,savedAt:''}),"
      "addO:()=>this.add('o'),addF:()=>this.add('f'),addT:()=>this.add('t'),online:this.state.online,swc:this.state.online?'sw on':'sw',onl:this.state.online?'Pupils can sit it with the class code':'Off. Paper only.',toggle:()=>{this.setState({online:!this.state.online});this.flash(this.state.online?'Online paper switched off.':'Online paper is on for JSS 1A.');},"
      "savedAt:this.state.savedAt,status:this.state.savedAt?'Saved at '+this.state.savedAt:'Unsaved changes',stc:this.state.savedAt?'tag t-g':'tag t-ys',save:()=>{const d=new Date();this.setState({savedAt:String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')});this.flash('Paper saved. You can edit it any time.');},toast:this.state.toast};}\n}")
    opt = lambda L: ('<div class="{{q.c' + L + '}}"><button type="button" onClick="{{q.s' + L + '}}" aria-label="Make ' + L + ' the correct answer">' + L + '</button><input value="{{q.' + L.lower() + '}}" onInput="{{q.on' + L + '}}" placeholder="Option ' + L + '" aria-label="Option ' + L + '">'
                     '<sc-if value="{{q.ok' + L + '}}" hint-placeholder-val="{{ false }}"><span>&#10003; CORRECT</span></sc-if></div>')
    q = ('<div class="{{q.card}}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span class="qn">Q{{q.n}}</span><span class="{{q.tc}}">{{q.type}}</span><span style="flex:1"></span>'
      '<label style="font-size:12px;font-weight:600;color:#5b6670">Marks <input class="in" style="width:56px;height:32px;text-align:center;padding:0;font-weight:700;margin-left:4px" inputMode="numeric" value="{{q.m}}" onInput="{{q.onM}}"></label>'
      '<button type="button" class="ib" onClick="{{q.up}}" aria-label="Move question {{q.n}} up">' + ic('up', 15) + '</button><button type="button" class="ib" onClick="{{q.down}}" aria-label="Move question {{q.n}} down">' + ic('down', 15) + '</button><button type="button" class="ib d" onClick="{{q.del}}" aria-label="Delete question {{q.n}}">' + ic('x', 15) + '</button></div>'
      '<textarea class="in" rows="2" value="{{q.x}}" onInput="{{q.onX}}" placeholder="{{q.ph}}" aria-label="Question {{q.n}} text"></textarea>'
      '<sc-if value="{{q.isO}}" hint-placeholder-val="{{ true }}"><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px">' + opt('A') + opt('B') + opt('C') + opt('D') + '</div>'
      '<div class="sub" style="margin-top:6px;font-size:12px">Click a letter to set the correct answer. Pupils never see which one is marked.</div></sc-if></div>')
    body = ('<div style="flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 292px;gap:14px">'
      '<div style="display:flex;flex-direction:column;min-height:0;gap:10px"><div class="card" style="flex:none;display:grid;grid-template-columns:1.7fr 1fr 1fr 96px;gap:10px;padding:12px 14px"><div><label class="fl" for="et">PAPER TITLE</label><input id="et" class="in" value="{{title}}" onInput="{{onTitle}}"></div>'
      '<div><label class="fl" for="es">SUBJECT</label><input id="es" class="in" value="{{subj}}" onInput="{{onSubj}}"></div><div><label class="fl" for="ec">CLASS</label><input id="ec" class="in" value="{{cls}}" onInput="{{onCls}}"></div><div><label class="fl" for="em">MINUTES</label><input id="em" class="in" inputMode="numeric" value="{{mins}}" onInput="{{onMins}}"></div></div>'
      '<div class="scr" style="flex:1;padding-right:4px"><sc-for list="{{qs}}" as="q" hint-placeholder-count="3">' + q + '</sc-for>'
      '<sc-if value="{{none}}" hint-placeholder-val="{{ false }}">' + empty('ill', 'No questions yet', 'Add your first question with one of the three buttons below. You can reorder and edit them at any time.') + '</sc-if></div>'
      '<div style="flex:none;display:flex;gap:8px"><button type="button" class="addq" onClick="{{addO}}">' + ic('plus', 16) + 'Objective question</button><button type="button" class="addq" onClick="{{addF}}">' + ic('plus', 16) + 'Fill in the gap</button><button type="button" class="addq" onClick="{{addT}}">' + ic('plus', 16) + 'Theory question</button></div></div>'
      '<div class="g" style="grid-template-columns:1fr;align-self:start"><div class="c bl"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lb">TOTAL MARKS</span><span class="{{stc}}">{{status}}</span></div><div class="big x" style="margin-top:6px;font-size:56px;line-height:56px">{{total}}</div><div class="sub">{{count}} questions &middot; {{mins}} minutes</div></div>'
      '<div class="c"><div class="lb">MARKS BY SECTION</div><div class="mix"><i style="{{fO}}"></i><i style="{{fF}}"></i><i style="{{fT}}"></i></div>'
      '<div style="display:grid;grid-template-columns:auto 1fr auto;gap:5px 8px;font-size:13px;margin-top:10px;align-items:center"><i style="width:10px;height:10px;background:#2746fb"></i><span>{{nO}} objective</span><b>{{mO}}</b><i style="width:10px;height:10px;background:#efbc2c"></i><span>{{nF}} fill in the gap</span><b>{{mF}}</b><i style="width:10px;height:10px;background:#0d1330"></i><span>{{nT}} theory</span><b>{{mT}}</b></div></div>'
      '<div class="c" style="display:flex;align-items:center;justify-content:space-between;gap:10px"><div><b style="font-size:14px">Offer it online</b><div class="sub" style="font-size:12px">{{onl}}</div></div><button type="button" class="{{swc}}" onClick="{{toggle}}" role="switch" aria-label="Offer it online"></button></div>'
      '<div class="c" style="display:flex;flex-direction:column;gap:8px"><button type="button" class="btn" style="height:46px" onClick="{{save}}">Save paper</button><a class="btn gh" href="TExamPrint.dc.html">' + ic('print', 16) + 'Print preview</a></div></div></div>' + TOAST)
    screen('TExamEditor', 'teacher', 'TExams', crumb(('Exam papers', 'TExams'), 'Editable any time'), 'Build an exam', '<a class="btn gh" href="TExams.dc.html">All papers</a>', body, logic, css=EX_CSS, title='Termy exam editor')

# ---------------- Exam print preview ----------------
def exam_print():
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={ans:false,toast:''};}\n" + TOAST_JS + "\nrenderVals(){return {ans:this.state.ans,cls:this.state.ans?'tab on':'tab',cls0:this.state.ans?'tab':'tab on',on:()=>this.setState({ans:true}),off:()=>this.setState({ans:false}),copy:this.state.ans?'Marking scheme, for the teacher only':'Pupil copy',toast:this.state.toast,pr:()=>this.flash('Sent to print. Choose Save as PDF to keep a copy.')};}\n}")
    opt = lambda a, b, c, d: '<div style="display:grid;grid-template-columns:1fr 1fr;gap:2px 20px;font-size:13px;margin:4px 0 12px 20px"><span>A. ' + a + '</span><span>B. ' + b + '</span><span>C. ' + c + '</span><span>D. ' + d + '</span></div>'
    ans = lambda t: '<sc-if value="{{ans}}" hint-placeholder-val="{{ false }}"><div style="margin:0 0 10px 20px;font-size:13px;color:#0a7a4b;font-weight:700">Answer: ' + t + '</div></sc-if>'
    paper = ('<div style="background:#fff;width:620px;flex:none;min-height:877px;height:auto;box-sizing:border-box;margin:0 auto 24px;padding:34px 44px;border-radius:0;box-shadow:0 1px 3px rgba(13,19,48,.12),0 12px 32px rgba(13,19,48,.10);font-family:Georgia,serif;color:#111;font-size:14px;line-height:20px">'
      '<div style="text-align:center;border-bottom:2px solid #111;padding-bottom:12px"><div style="font-size:20px;font-weight:700">MODEL COLLEGE, IKEJA</div><div style="font-size:15px;margin-top:2px">FIRST TERM EXAMINATION 2026/2027</div><div style="margin-top:6px"><b>ENGLISH LANGUAGE</b> &middot; JSS 1A &middot; Time: 1 hour 30 minutes &middot; 31 marks</div></div>'
      '<div style="display:flex;justify-content:space-between;margin:12px 0;font-size:13px"><span>Name: ______________________________</span><span>Date: ___/___/______</span></div>'
      '<div style="font-weight:700;margin-bottom:6px">SECTION A: OBJECTIVE (6 marks). Answer all questions.</div>'
      '<div>1. Choose the word that is opposite in meaning to &lsquo;ancient&rsquo;. (2 marks)</div>' + opt('modern', 'old', 'large', 'weak') + ans('A')
      + '<div>2. Which of these is a proper noun? (2 marks)</div>' + opt('city', 'Lagos', 'river', 'school') + ans('B')
      + '<div>3. She ____ to school every day. (2 marks)</div>' + ans('goes') + '<div style="margin-bottom:12px"></div>'
      '<div style="font-weight:700;margin:10px 0 6px">SECTION B: THEORY (25 marks). Answer both questions.</div>'
      '<div>4. Write a letter to your friend telling him about your first term at school. (15 marks)</div>' + ans('Mark for format 3, content 6, expression 4, accuracy 2.') + '<div style="height:44px"></div>'
      '<div>5. Explain the difference between a simile and a metaphor, with one example each. (10 marks)</div>' + ans('A simile compares with like or as. A metaphor says one thing is another.')
      + '<div style="text-align:center;margin-top:22px;font-size:13px">END OF PAPER</div></div>')
    side = ('<div class="g" style="grid-template-columns:1fr;width:270px;align-self:start"><div class="c"><div class="lb">YOU ARE LOOKING AT</div><div style="font-weight:600;margin-top:6px;font-size:14px">{{copy}}</div><div class="tabs" style="margin-top:10px"><button type="button" class="{{cls0}}" onClick="{{off}}">Pupil copy</button><button type="button" class="{{cls}}" onClick="{{on}}">With answers</button></div></div>'
      '<div class="c"><div class="lb">PAPER</div><div style="font-size:13px;line-height:22px;margin-top:6px">A4, portrait, 1 page<br>5 questions, 31 marks<br>26 copies for JSS 1A</div></div>'
      '<div class="c" style="display:flex;flex-direction:column;gap:8px"><button type="button" class="btn" style="height:46px" onClick="{{pr}}">' + ic('print', 16) + 'Print or save PDF</button><a class="btn gh" href="TExamEditor.dc.html">' + ic('pen', 16) + 'Back to editor</a></div></div>')
    body = ('<div style="flex:1;min-height:0;display:flex;gap:14px"><div class="pscroll" aria-label="Exam paper preview, scroll to read" tabindex="0" style="flex:1;min-width:0;overflow-y:auto;scrollbar-width:thin;padding:4px 0 0">' + paper + '</div>' + side + '</div>' + TOAST)
    screen('TExamPrint', 'teacher', 'TExams', crumb(('Exam papers', 'TExams'), ('Editor', 'TExamEditor'), 'Print preview'), 'English first term exam', '', body, logic, title='Termy exam print preview')

# ---------------- Profile & notifications (shared template) ----------------
def profile(role):
    admin = role == 'admin'
    name = 'Mr Emmanuel Adeleke' if admin else 'Mrs Chioma Okonkwo'
    sub = 'School admin &middot; Model College, Ikeja' if admin else 'Class teacher, JSS 1A &middot; English'
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={a:true,b:true,c:false,toast:''};}\n" + TOAST_JS + "\nrenderVals(){const s=this.state;const sw=v=>v?'sc-sw on':'sc-sw';return {a:sw(s.a),b:sw(s.b),c:sw(s.c),ta:()=>this.setState({a:!s.a}),tb:()=>this.setState({b:!s.b}),tc:()=>this.setState({c:!s.c}),toast:s.toast,save:()=>this.flash('Profile saved.'),pw:()=>this.flash('Password reset link sent to your email.')};}\n}")
    row = lambda t, d, k: '<div class="sc-row"><div style="flex:1;min-width:0"><div class="sc-rt">' + t + '</div><div class="sc-d">' + d + '</div></div><button type="button" class="{{' + k + '}}" onClick="{{t' + k + '}}" role="switch" aria-label="' + t + '"><i></i></button></div>'
    fld = lambda lab, val, idn: '<div class="sc-f"><label class="sc-l" for="' + idn + '">' + lab + '</label><input id="' + idn + '" class="sc-in" value="' + val + '"></div>'
    acct = ('<div class="sc-row"><div style="flex:1"><div class="sc-rt">Model College, Ikeja</div><div class="sc-d">18 classes &middot; 640 pupils &middot; 31 teachers</div></div><a class="sc-b o sm" href="Setup.dc.html">School setup</a></div>' if admin else
            '<div class="sc-row"><div style="flex:1"><div class="sc-rt">Class code <span class="sc-kbd">JSS1A7</span></div><div class="sc-d">You sign in with this code. Ask the admin if it stops working.</div></div><a class="sc-b o sm" href="THelp.dc.html">Help</a></div>')
    body = ('<div style="flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:16px;align-content:start" class="rise">'
      '<div class="scard" style="gap:20px"><div class="sc-h"><div class="sc-t" style="font-size:20px">Profile</div><div class="sc-d">This is how other staff see you in Termy.</div></div>'
      '<div style="display:flex;align-items:center;gap:14px"><div class="sc-av' + ('' if admin else ' b') + '">' + initials(name) + '</div><div><div style="font-size:16px;font-weight:600">' + name + '</div><div class="sc-d">' + sub + '</div></div><span class="sc-badge" style="margin-left:auto">' + ('Admin' if admin else 'Class teacher') + '</span></div><div class="sc-sep"></div>'
      + fld('Full name', name, 'pf1') + '<div style="display:grid;grid-template-columns:1fr 1.5fr;gap:12px">' + fld('Phone', '+234 803 555 0142' if admin else '+234 803 555 0117', 'pf2') + fld('Email', 'e.adeleke@modelcollege.example' if admin else 'c.okonkwo@modelcollege.example', 'pf3') + '</div>'
      '<div style="display:flex;gap:8px"><button type="button" class="sc-b" style="width:auto;padding:0 16px" onClick="{{save}}">Save changes</button><button type="button" class="sc-b o" style="width:auto;padding:0 16px" onClick="{{pw}}">Reset password</button></div></div>'
      '<div style="display:flex;flex-direction:column;gap:16px"><div class="scard" style="gap:4px;padding:22px 24px"><div class="sc-h" style="margin-bottom:8px"><div class="sc-t" style="font-size:18px">Notifications</div><div class="sc-d">Choose what Termy tells you about.</div></div>'
      + row('Absent alerts', 'When a pupil is absent two days in a row', 'a') + row('Register reminders', 'At 08:30 if a register is still open', 'b') + row('Weekly summary', 'An email every Friday afternoon', 'c') + '</div>'
      '<div class="scard" style="gap:4px;padding:22px 24px"><div class="sc-h" style="margin-bottom:8px"><div class="sc-t" style="font-size:18px">Account</div></div>' + acct
      + '<div class="sc-row" style="border-bottom:0"><div style="flex:1"><div class="sc-rt">Sign out</div><div class="sc-d">Sign out of Termy on this computer.</div></div><a class="sc-b o sm dng" href="' + ('Login' if admin else 'SchoolCode') + '.dc.html">Sign out</a></div></div></div></div>' + TOAST)
    screen('AProfile' if admin else 'TProfile', role, '', 'YOUR ACCOUNT', 'Profile and settings', '<a class="btn gh" href="' + ('AdminHome' if admin else 'TeacherHome') + '.dc.html">Back to today</a>', body, logic, title='Termy profile')

def notes(role):
    admin = role == 'admin'
    items = ([('alert', 'rd', 'Miss Ngozi Okeke is away today. JSS 1C has no register yet.', 'Today, 08:41', 'ATakeover', 'Cover class', 1), ('chart', 'gd', 'JSS 2B attendance fell to 88% this week.', 'Today, 08:10', 'AStats', 'See statistics', 1),
              ('alert', 'rd', 'Mrs Hadiza Yusuf is away today. SS 1B has no register yet.', 'Today, 07:58', 'ATakeover', 'Cover class', 1), ('import', '', 'Import finished: 12 pupils added to SS 1C.', 'Today, 07:40', 'Import', 'Open import', 1),
              ('users', 't', 'Mr Sunday Okafor accepted your invite.', 'Yesterday, 16:05', 'ATeachers', 'View teachers', 0), ('file', 't', 'Weekly summary for week 8 is ready to export.', 'Friday 13/11', 'Export', 'Open export', 0)]
             if admin else
             [('cal', '', 'Admin added English, JSS 1A to your timetable for Friday, Period 2.', 'Today, 07:55', 'TTimetable', 'View timetable', 1), ('grade', 'gd', 'English CA 2 scores are due on Friday 20/11/2026. 12 pupils still to enter.', 'Yesterday, 15:30', 'TGrades', 'Enter grades', 1),
              ('alert', 'rd', 'Fatima Abubakar has been absent two days in a row.', 'Yesterday, 08:20', 'TPupil', 'Open profile', 1), ('card', 't', 'Report cards are open. Approve each one when its scores are in.', 'Friday 13/11', 'TReports', 'Report cards', 0), ('file', 't', 'Mathematics CA 2 is live online for JSS 1A.', 'Tuesday 10/11', 'TExams', 'Exam papers', 0)])
    n_new = sum(1 for i in items if i[6])
    logic = ("class Component extends DCLogic {\nconstructor(p){super(p);this.state={read:false};}\nrenderVals(){const r=this.state.read;return {dot:r?'background:transparent':'background:#b3261e',fw:r?'font-weight:500':'font-weight:700',n:r?0:__N__,mark:()=>this.setState({read:true}),lab:r?'All read':'Mark all read',dis:r};}\n}").replace('__N__', str(n_new))
    def it(x):
        icn, tone, t, w, go, lab, new = x
        return ('<a class="c" href="' + go + '.dc.html" style="display:flex;align-items:center;gap:14px;border-bottom:1px solid #e6ebf7;padding:0 18px;height:66px">' + ('<span style="width:8px;height:8px;flex:none;border-radius:50%;{{dot}}"></span>' if new else '<span style="width:8px;flex:none"></span>')
                + sq(icn, tone + ' lg', 18) + '<div style="flex:1;min-width:0"><div style="font-size:15px;' + ('{{fw}}' if new else 'font-weight:500') + '">' + t + '</div><div class="sub" style="font-size:12px">' + w + '</div></div><span class="tl">' + lab + ' &rarr;</span></a>')
    body = '<div class="card scr rise" style="flex:1"><div class="ch" style="background:#f3f6fd"><span class="lb">{{n}} NEW</span><span class="sub" style="font-size:12px">Newest first</span></div>' + ''.join(it(x) for x in items) + '<div style="padding:18px;text-align:center" class="sub">That is everything from the last 7 days.</div></div>'
    screen('ANotes' if admin else 'TNotes', role, '', 'NOTIFICATIONS', 'What needs you', '<button type="button" class="btn gh" onClick="{{mark}}" disabled="{{dis}}">{{lab}}</button>', body, logic, title='Termy notifications')

def build_teacher():
    teacher_home(); attendance(); pupils(); grades(); reports(); timetable(); tstats(); exams(); exam_editor(); exam_print()
    profile('teacher'); notes('teacher')
