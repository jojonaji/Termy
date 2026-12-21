const ROOT=require('path').resolve(__dirname,'..')+'/';
// Snapshot every mobile app route into a static 390px-wide canvas board (full height, for commenting).
const {chromium}=require('playwright');const fs=require('fs');
const S=ROOT+'';
const OUT=S+'canvas/project/mobile/';fs.mkdirSync(OUT,{recursive:true});
const R=[['/login','Sign in'],['/forgot','Forgot password'],['/signup','Create account'],['/help','Help'],['/profile','Profile and settings'],
['/t/home','Teacher: Today'],['/t/register','Teacher: Take register'],['/t/grades','Teacher: Grades'],['/t/exams','Teacher: Exams'],['/t/exam','Teacher: Exam paper'],['/t/print','Teacher: Print preview'],['/t/timetable','Teacher: Timetable'],['/t/stats','Teacher: Class stats'],['/t/pupils','Teacher: Pupils'],['/t/pupil','Teacher: Pupil'],['/t/reports','Teacher: Report cards'],['/t/notes','Teacher: Notifications'],['/t/more','Teacher: More'],
['/a/home','Admin: School today'],['/a/classes','Admin: Classes'],['/a/class','Admin: Class'],['/a/teachers','Admin: Teachers'],['/a/teacher','Admin: Teacher'],['/a/stats','Admin: Statistics'],['/a/cover','Admin: Cover a class'],['/a/absent','Admin: Absent today'],['/a/export','Admin: Export'],['/a/history','Admin: History'],['/a/import','Admin: Import'],['/a/setup','Admin: Setup'],['/a/notes','Admin: Notifications'],['/a/fees','Admin: Fees'],['/a/staffpay','Admin: Staff pay'],['/a/staffone','Admin: Staff payment'],['/a/staffimp','Admin: Import staff payments'],['/a/exp','Admin: Expenses'],['/a/expone','Admin: One expense'],['/a/cards','Admin: ID cards'],['/a/card','Admin: One ID card'],['/a/goals','Admin: School goals'],['/a/bus','Admin: Transport'],['/a/busone','Admin: Bus route'],['/a/store','Admin: Stores'],['/a/storeone','Admin: Store item'],['/t/conduct','Teacher: Conduct and skills'],['/t/activities','Teacher: Activities and honours'],['/t/card','Teacher: Print report card'],['/a/rcset','Admin: Report card settings'],['/a/reorder','Admin: Reorder list'],['/a/insight','Admin: Insight Pro'],['/a/insightc','Admin: Insight, JSS 1A'],['/a/risk','Admin: Insight, one pupil'],['/t/insight','Teacher: Class insight'],['/t/risk','Teacher: Insight, one pupil'],['/n/home','Network: Home'],['/n/campus','Network: One campus'],['/n/compare','Network: Compare'],['/n/more','Network: Campuses'],['/t/cbt','Teacher: Online test'],['/t/cbtres','Teacher: Online test results'],['/t/cbtmark','Teacher: Mark a pupil'],['/s/test','Pupil: Take the test'],['/a/parents','Admin: Parent Connect'],['/p/home','Parent: Their page'],['/t/hw','Teacher: Homework'],['/t/hwone','Teacher: Homework detail'],['/a/adm','Admin: Admissions'],['/a/applicant','Admin: Applicant'],['/a/fee','Admin: Pupil fee'],['/t/fees','Teacher: Fees'],['/t/fee','Teacher: Pupil fee'],['/a/more','Admin: More']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({path:S+'fonts/local.css',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({path:S+'fonts/'+r.request().url().split('/').pop(),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}}));
const html=fs.readFileSync(S+'mobileapp/index.html','utf8');
const css=html.slice(html.indexOf('<style>')+7,html.indexOf('</style>'));
const imp=(css.match(/@import url\('([^']+)'\);/)||[])[1];const css2=css.replace(/@import url\('[^']+'\);/,'');
await p.setContent('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'+html);
const out=[];
for(const [r,title] of R){await p.evaluate(h=>{location.hash=h;try{localStorage.clear()}catch(e){}},r);await p.waitForTimeout(700);
 const snap=await p.evaluate(()=>{const sh=document.getElementById('shell');
  sh.querySelectorAll('input,textarea').forEach(i=>{if(i.type==='checkbox'||i.type==='radio'){if(i.checked)i.setAttribute('checked','');else i.removeAttribute('checked');}else if(i.tagName==='TEXTAREA'){i.textContent=i.value;}else i.setAttribute('value',i.value);});
  sh.querySelectorAll('.view').forEach(v=>{v.style.animation='none';});
  const c=sh.cloneNode(true);const tb=c.querySelector('#tabs');if(tb&&tb.firstChild)c.insertBefore(tb,c.firstChild);c.querySelectorAll('script').forEach(s=>s.remove());
  c.querySelectorAll('[style]').forEach(e=>{if(/animation/.test(e.getAttribute('style')))e.style.animation='none';});
  return c.outerHTML;});
 // measure full height with scrolling content unrolled
 const h=await p.evaluate(()=>{const sh=document.getElementById('shell'),ap=document.getElementById('app');const old=[sh.style.height,ap.style.overflow,ap.style.flex];sh.style.height='auto';sh.style.position='relative';ap.style.overflow='visible';ap.style.flex='none';const hh=Math.ceil(sh.getBoundingClientRect().height);sh.style.height=old[0];sh.style.position='';ap.style.overflow=old[1];ap.style.flex=old[2];return Math.max(844,hh);});
 const stem='m'+r.replace(/\//g,'-');
 const doc='<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Termy mobile: '+title+'</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
  +(imp?'<link rel="stylesheet" href="'+imp.replace(/&/g,'&amp;')+'">\n':'')
  +'<style>\n'+css2+'\n/* canvas snapshot: whole screen unrolled, nav at the bottom */\nbody{min-height:0;background:#dfe5f3}\n#shell{position:relative!important;height:auto!important;margin:0!important;max-width:none;width:390px;min-height:844px}\n#app{overflow:visible!important;flex:none!important}\n.view{animation:none!important}\n</style>\n</helmet>\n'
  +snap.replace(/\{\{/g,'{ {')+'\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":390,"height":'+h+'}}\'>\nclass Component extends DCLogic {\nrenderVals() { return {}; }\n}\n</script>\n</body>\n</html>\n';
 fs.writeFileSync(OUT+stem+'.dc.html',doc);out.push({file:'mobile/'+stem+'.dc.html',title:'Mobile: '+title,h,r});}
fs.writeFileSync(S+'deploy/mboards.json',JSON.stringify(out,null,1));console.log(out.length,'boards',out.map(o=>o.h).join(','));await b.close();})();
