const ROOT=require('path').resolve(__dirname,'..')+'/';
const {chromium}=require('playwright');const fs=require('fs');
const S=ROOT+'';
const R=(process.env.R||'/t/home,/t/register,/t/grades,/a/home').split(',');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({path:S+'fonts/local.css',contentType:'text/css'}));
await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({path:S+'fonts/'+r.request().url().split('/').pop(),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}}));
await p.setContent('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'+fs.readFileSync(S+'mobileapp/index.html','utf8'));
for(const r of R){await p.evaluate(h=>{location.hash=h},r);await p.waitForTimeout(900);await p.screenshot({path:S+'mobileapp/soft'+r.replace(/\//g,'_')+'.png'});}
console.log('errors',errs);await b.close();})();
