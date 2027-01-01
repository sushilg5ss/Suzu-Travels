const {chromium,devices}=require('playwright');const fs=require('fs');
const src=process.argv[2];const AXE=fs.readFileSync(__dirname+'/axe/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();const out={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
const ctx=await b.newContext({...opts,serviceWorkers:'block'});const h=fs.readFileSync(src,'utf8');
await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||/^https:\/\/suzutravels\.com\/[?#]/.test(s)},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
await ctx.route(/admin-ajax\.php/,r=>r.fulfill({status:200,body:'{}'}));
const p=await ctx.newPage();await p.goto('https://suzutravels.com/?nc=1',{waitUntil:'load'});await p.waitForTimeout(4000);
// scroll through page to trigger lazy blocks
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0)});await p.waitForTimeout(1500);
await p.addScriptTag({content:AXE});
const r=await p.evaluate(async()=>{const res=await axe.run(document,{resultTypes:['violations'],runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa']}});
 return res.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,nodes:v.nodes.slice(0,40).map(x=>({t:x.target.join(' ').slice(0,110),s:(x.failureSummary||'').replace(/\s+/g,' ').slice(0,150),h:x.html.slice(0,140)}))}))});
out[name]=r;await ctx.close()}
fs.writeFileSync(process.argv[3],JSON.stringify(out,null,1));
for(const k in out){console.log('==',k);out[k].forEach(v=>console.log(v.id,v.impact,v.n))}
await b.close()})();
