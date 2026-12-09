// node axe_nz.js <html> -> axe violations inside nz / tp / sbx layers (local routed copy)
const {chromium,devices}=require('playwright');const fs=require('fs');
const src=process.argv[2]; const axe=fs.readFileSync(__dirname+'/../node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();const out={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',{...devices['Pixel 7']}]]){
 const ctx=await b.newContext({...opts,serviceWorkers:'block'});const html=fs.readFileSync(src,'utf8');
 await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||s.startsWith('https://suzutravels.com/?')},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
 await ctx.route(/admin-ajax\.php/,r=>r.fulfill({status:200,body:'{}'}));await ctx.addInitScript(()=>{navigator.sendBeacon=()=>true;});
 const p=await ctx.newPage();await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000});await p.waitForTimeout(3000);
 await p.evaluate(()=>{document.querySelectorAll('#nz-explore details,#nz-pop details,#nz-wxa,details.nz-xm').forEach(d=>d.open=true);document.querySelectorAll('*').forEach(e=>{if(getComputedStyle(e).contentVisibility==='auto')e.style.contentVisibility='visible'})});
 await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)});await p.waitForTimeout(1500);
 await p.addScriptTag({content:axe});
 const r=await p.evaluate(async()=>{const res=await axe.run(document,{resultTypes:['violations']});
  return res.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.filter(n=>/nz|tp-|tpe|sbx|nzw/.test(n.target.join(' ')+n.html.slice(0,200))).map(n=>({t:n.target.join(' ').slice(0,90),h:n.html.slice(0,110),s:(n.failureSummary||'').replace(/\s+/g,' ').slice(0,160)}))})).filter(v=>v.nodes.length)});
 out[name]=r;await ctx.close();}
console.log(JSON.stringify(out,null,1));await b.close();})();
