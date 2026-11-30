const ROOT=require('path').resolve(__dirname,'..')+'/';
const {chromium}=require('playwright');
const S=ROOT+'';const B=process.env.BASE||'http://127.0.0.1:8765';const LOCAL=!process.env.BASE;
(async()=>{const b=await chromium.launch();
async function pg(vp,mobile){const c=await b.newContext({viewport:vp,isMobile:!!mobile,hasTouch:!!mobile});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('response',r=>{if(r.status()>=400)p.errs.push(r.status()+' '+r.url())});
 if(LOCAL){await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({path:S+'fonts/local.css',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({path:S+'fonts/'+r.request().url().split('/').pop(),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}}));}
 return p;}
const d=await pg({width:1440,height:900});
// every web-app page loads, and all internal links resolve
const fs=require('fs');const pages=fs.readdirSync(S+'deploy/site/web-app').map(f=>'/web-app/'+f.replace('.html',''));
const seen=new Set();const bad=[];
for(const u of ['/','/pricing','/about','/team','/contact','/login','/class-code','/signup','/forgot',...pages]){await d.goto(B+u);await d.waitForTimeout(500);
 if(d.errs.length){console.log('ERR',u,d.errs.splice(0));}
 const hs=await d.evaluate(()=>[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')));hs.forEach(h=>{if(h.startsWith('/'))seen.add(h.split('#')[0]);});}
if(LOCAL){for(const h of seen){const r=await d.request.get(B+h);if(r.status()>=400)bad.push(h+' '+r.status());}}else{require('fs').writeFileSync(S+'deploy/links.txt',[...seen].join('\n'));}
console.log('pages',pages.length,'internal links',seen.size,'bad',bad);
await d.goto(B+'/');await d.waitForTimeout(900);await d.screenshot({path:S+'deploy/f_home.png'});
await d.click('.demo-fab');await d.waitForTimeout(900);console.log('desk fab ->',d.url());
await d.click('a.btn');await d.waitForTimeout(1200);console.log('sign in ->',d.url());await d.screenshot({path:S+'deploy/f_admin.png'});
await d.goto(B+'/app#/t/grades');await d.waitForTimeout(900);console.log('desk /app#/t/grades ->',d.url());
const w=await pg({width:2560,height:1300});await w.goto(B+'/pricing');await w.waitForTimeout(900);await w.screenshot({path:S+'deploy/f_2560.png'});
const m=await pg({width:390,height:844},1);await m.goto(B+'/');await m.waitForURL(/\/m/);await m.waitForTimeout(1000);await m.screenshot({path:S+'deploy/f_m.png'});
await m.click('.demo-fab');await m.waitForTimeout(900);console.log('phone fab ->',m.url());
await m.goto(B+'/web-app/t-grades');await m.waitForTimeout(900);console.log('phone web-app/t-grades ->',m.url(),m.errs);
await b.close();})();
