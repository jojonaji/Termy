const ROOT=require('path').resolve(__dirname,'..')+'/';
// Mini DC runtime for local previews: node dcprev.js <outdir-with-dc-files> <shotdir> name1 name2 ...
const {chromium}=require('playwright');const fs=require('fs');
const dir=process.argv[2],shots=process.argv[3],names=process.argv.slice(4);
const ENGINE=`
window.__boot=function(tpl,script){
 class DCLogic{constructor(p){this.props=p||{};this.state={};}setState(s){Object.assign(this.state,typeof s==='function'?s(this.state):s);window.__render();}}
 window.DCLogic=DCLogic;
 const C=new Function('DCLogic',script+'; return Component;')(DCLogic);
 const inst=new C({});window.__inst=inst;
 const root=document.getElementById('root');
 const get=(scope,path)=>{path=path.trim();if(path.startsWith('!'))return !get(scope,path.slice(1));let v;const parts=path.split('.');v=parts[0] in scope?scope[parts[0]]:undefined;for(let i=1;i<parts.length&&v!=null;i++)v=v[parts[i]];return v;};
 const sub=(str,scope)=>str.replace(/\\{\\{([^}]+)\\}\\}/g,(m,e)=>{const v=get(scope,e);return v==null?'':v;});
 function walk(node,scope){
  [...node.childNodes].forEach(ch=>{
   if(ch.nodeType===3){const tx=ch.textContent;if(!tx.includes('{{')||(ch.parentNode&&ch.parentNode.tagName==='TEXTAREA')){ch.textContent=sub(tx,scope);return;}const fr=document.createDocumentFragment();tx.split(/\\{\\{([^}]+)\\}\\}/g).forEach((part,ix)=>{if(ix&1){const v=get(scope,part);if(v==null||typeof v==='boolean')return;const sp=document.createElement('span');sp.className='sc-interp';sp.textContent=String(v);fr.appendChild(sp);}else if(part)fr.appendChild(document.createTextNode(part));});ch.replaceWith(fr);return;}
   if(ch.nodeType!==1)return;
   const tag=ch.tagName.toLowerCase();if((tag==='sc-for'||tag==='sc-if')&&ch.__orig===undefined)ch.__orig=ch.innerHTML;
   if(tag==='sc-for'){const m=ch.getAttribute('list').match(/\\{\\{(.+)\\}\\}/);const list=get(scope,m[1])||[];const as=ch.getAttribute('as');const frag=document.createDocumentFragment();
     list.forEach(item=>{const wrap=document.createElement('div');wrap.style.display='contents';wrap.innerHTML=ch.__orig;walk(wrap,{...scope,[as]:item});frag.appendChild(wrap);});ch.replaceWith(frag);return;}
   if(tag==='sc-if'){const m=ch.getAttribute('value').match(/\\{\\{(.+)\\}\\}/);const v=get(scope,m[1]);if(v){const wrap=document.createElement('div');wrap.style.display='contents';wrap.innerHTML=ch.__orig;walk(wrap,scope);ch.replaceWith(wrap);}else ch.remove();return;}
   [...ch.attributes].forEach(a=>{const mm=a.value.match(/^\\{\\{([^}]+)\\}\\}$/);
     if(/^on/i.test(a.name)){if(mm){const f=get(scope,mm[1]);const evt=a.name.slice(2).toLowerCase();ch.removeAttribute(a.name);if(typeof f==='function')ch.addEventListener(evt,f);}return;}
     if(mm&&(a.name==='disabled'||a.name==='aria-pressed')){const v=get(scope,mm[1]);if(a.name==='disabled'){if(v)ch.setAttribute('disabled','');else ch.removeAttribute('disabled');}return;}
     if(a.value.includes('{{'))ch.setAttribute(a.name,sub(a.value,scope));});
   if(ch.tagName==='TEXTAREA'&&ch.hasAttribute('value')){ch.value=ch.getAttribute('value');}
   walk(ch,scope);
  });
 }
 function prep(n){n.querySelectorAll('sc-for,sc-if').forEach(e=>{e.__orig=e.innerHTML;});}
 window.__render=function(){const vals=inst.renderVals();root.innerHTML=tpl;
   // mark originals bottom-up: tpl strings are re-parsed each render, so store orig on elements
   (function mark(n){n.querySelectorAll('sc-for,sc-if').forEach(e=>{e.__orig=e.innerHTML;});})(root);
   // nested: handled because orig is inner html string containing nested tags, re-marked in wrappers
   const origWalk=walk;walkTop(root,vals);};
 function walkTop(r,v){ // ensure nested sc-* inside wrappers get __orig
   const orig=Element.prototype;
   const fix=(n)=>{n.querySelectorAll('sc-for,sc-if').forEach(e=>{if(!e.__orig)e.__orig=e.innerHTML;});};
   const w2=(node,scope)=>{fix(node);walk(node,scope);};
   fix(r);walk(r,v);
 }
 window.__render();
};
`;
(async()=>{const b=await chromium.launch();const fails=[];
for(const n of names){
 const s=fs.readFileSync(dir+'/'+n+'.dc.html','utf8');
 const a=s.indexOf('<helmet>'),h2=s.indexOf('</helmet>');
 const css=s.slice(a+8,h2);const LG='data:image/png;base64,'+fs.readFileSync(ROOT+'logos/9aaaed5faad5b2e461e7fb4fb7126725.png').toString('base64');const body=s.slice(h2+9,s.indexOf('</x-dc>')).split('/_blob/8c0ef6cd7510e58ba7dd5558fb55de16').join(LG);
 const sc=s.slice(s.indexOf('data-dc-script'));const script=sc.slice(sc.indexOf('>')+1,sc.indexOf('</script>'));
 const p=await b.newPage({viewport:{width:1366,height:768}});const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('**/_blob/8c0ef6cd7510e58ba7dd5558fb55de16',r=>r.fulfill({path:ROOT+'logos/9aaaed5faad5b2e461e7fb4fb7126725.png'}));
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({path:ROOT+'fonts/local.css',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({path:ROOT+'fonts/'+r.request().url().split('/').pop(),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}}));
 await p.setContent('<!doctype html><meta charset=utf-8>'+css+'<div id="root"></div><script>'+ENGINE+'</script>');
 await p.evaluate(([t,sc])=>window.__boot(t,sc),[body,script]);
 await p.waitForTimeout(400);await p.evaluate(()=>document.fonts.ready);if(process.env.ACT){for(const sel of process.env.ACT.split('|')){if(sel.startsWith('type:')){const[_,q,v]=sel.split(':');await p.fill(q,v);}else{await p.locator(sel).first().click();}await p.waitForTimeout(120);}await p.waitForTimeout(900);}await p.waitForTimeout(150);
 // overflow check inside .app
 const info=await p.evaluate(()=>{const a=document.querySelector('.app');return a?{sw:a.scrollWidth,sh:a.scrollHeight,over:[...document.querySelectorAll('.main *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>1366.5||r.bottom>768.5}).length}:{}});
 if(process.env.SCROLLY){await p.evaluate(y=>{const m=document.querySelector('.main');if(m)m.scrollTop=+y;},process.env.SCROLLY);await p.waitForTimeout(300);}
 await p.screenshot({path:shots+'/'+n+(process.env.SUF||'')+'.png'});
 console.log(n,JSON.stringify(info),errs.length?errs:'ok');
 await p.close();}
await b.close();})();
