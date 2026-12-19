const ROOT=require('path').resolve(__dirname,'..')+'/';
const {chromium}=require('playwright');const fs=require('fs');
const base=ROOT+'mobileapp/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({path:ROOT+'fonts/local.css',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({path:ROOT+'fonts/'+r.request().url().split('/').pop(),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}}));const errs=[];const W=+(process.env.W||390);await p.setViewportSize({width:W,height:W<380?740:844});const SH=(process.env.SHOTS||'').split(',');const dead=new Set();p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
const html=fs.readFileSync(base+'index.html','utf8');
await p.setContent('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'+html);
const routes=['/login','/forgot','/signup','/help','/profile','/t/home','/t/register','/t/grades','/t/exams','/t/exam','/t/print','/t/timetable','/t/stats','/t/pupils','/t/pupil','/t/reports','/t/notes','/t/more','/a/home','/a/classes','/a/class','/a/teachers','/a/teacher','/a/stats','/a/cover','/a/absent','/a/export','/a/history','/a/import','/a/setup','/a/notes','/a/more','/a/fees','/a/fee','/a/staffpay','/a/staffone','/a/staffimp','/a/exp','/a/expone','/a/cards','/a/card','/n/home','/n/campus','/n/compare','/n/more','/t/cbt','/t/cbtres','/t/cbtmark','/s/test','/a/parents','/p/home','/t/hw','/t/hwone','/a/adm','/a/applicant','/t/fees','/t/fee'];
for(const r of routes){await p.evaluate(h=>{location.hash=h},r);await p.waitForTimeout(800);
 const info=await p.evaluate(()=>({sw:document.getElementById('app').scrollWidth,cw:document.getElementById('app').clientWidth,len:document.getElementById('app').innerText.length}));
 if(info.sw>info.cw+1||info.len<20)console.log('PROBLEM',r,info);const hs=await p.evaluate(()=>[...document.querySelectorAll('#shell a[href]')].map(x=>x.getAttribute('href')));hs.forEach(h=>{if(h.startsWith('#')){if(!routes.includes(h.slice(1)))dead.add(r+' -> '+h);}else if(!/^(tel:|https:)/.test(h))dead.add(r+' -> '+h);});const ov=await p.evaluate(()=>{const s=document.getElementById('shell').getBoundingClientRect();return [...document.querySelectorAll('#app *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&(b.right>s.right+1||b.left<s.left-1)&&!e.closest('.tabs')&&!e.closest('.hero')}).length});if(ov)console.log('CLIPPED',r,ov);if(SH.includes(r)){await p.waitForTimeout(700);await p.screenshot({path:base+'n'+r.replace(/\//g,'_')+'_'+W+'.png'});}
 if(['/login','/t/home','/t/register','/t/exam','/a/home','/a/cover','/t/grades'].includes(r)){}}
// interactions
await p.evaluate(()=>{location.hash='/t/register'});await p.waitForTimeout(200);
await p.click('[data-a=markall]');await p.click('[data-a=mark][data-i="2"][data-v=A]');await p.waitForTimeout(150);
console.log('save label',await p.textContent('.stick .btn'));await p.click('[data-a=savereg]');await p.waitForTimeout(150);console.log('saved banner',(await p.textContent('#app')).includes('Register saved'));
await p.evaluate(()=>{location.hash='/t/grades'});await p.waitForTimeout(200);await p.fill('[data-a=score][data-i="0"][data-k="2"]','59');console.log('grade tag',await p.textContent('.row .tag'));
await p.evaluate(()=>{location.hash='/t/exam'});await p.waitForTimeout(200);await p.click('[data-a=qadd][data-v=t]');console.log('qs',await p.locator('[data-a=qx]').count());await p.click('[data-a=esave]');
await p.evaluate(()=>{location.hash='/login'});await p.waitForTimeout(200);await p.click('[data-a=lg][data-v=teacher]');await p.fill('#code','jss1a7');await p.waitForTimeout(200);console.log('found',(await p.textContent('#app')).includes('FOUND'));
console.log('dead links',[...dead]);console.log('errors',errs);await b.close();})();
