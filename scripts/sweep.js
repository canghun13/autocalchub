// Mobile overflow sweep at 390px. Usage: python3 -m http.server 8777 (repo root) & node scripts/sweep.js [path-substring]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const root=path.join(__dirname,'..');const sm=fs.readFileSync(path.join(root,'sitemap.xml'),'utf8');
let urls=[...sm.matchAll(/<loc>https:\/\/autocalchub\.com\/([^<]*)<\/loc>/g)].map(m=>m[1]);urls.push('404.html');
const only=process.argv[2];if(only)urls=urls.filter(u=>u.includes(only));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});let bad=0;
for(const u of urls){const errs=[];p.removeAllListeners('pageerror');p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:8777/'+u,{waitUntil:'load'});await p.waitForTimeout(150);
 const r=await p.evaluate(()=>{const W=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')return;
   let a=e.parentElement,clip=false;while(a&&a!==document.body){const cs=getComputedStyle(a);if(/(auto|scroll|hidden)/.test(cs.overflowX)){clip=true;break}a=a.parentElement}
   if(clip)return;const r=e.getBoundingClientRect();if(r.width&&r.right>W+1)o.push((e.tagName+'.'+e.className).slice(0,40)+':'+Math.round(r.right))});
   return {sw:document.documentElement.scrollWidth>W,o:o.slice(0,4)}});
 if(r.sw||r.o.length||errs.length){bad++;console.log('BAD',u,JSON.stringify(r),errs.slice(0,2))}}
console.log('checked',urls.length,'bad',bad);await b.close();})();
