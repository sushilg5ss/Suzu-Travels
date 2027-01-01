const {chromium,devices}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const out={};
for(const f of process.argv.slice(2)){const h=fs.readFileSync(f,'utf8');const rows=[];
 for(let i=0;i<3;i++){const ctx=await b.newContext({...devices['Pixel 7'],serviceWorkers:'block'});
  await ctx.route(u=>/^https:\/\/suzutravels\.com\/(\?|$)/.test(u.toString()),r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
  await ctx.route(/admin-ajax/,r=>r.fulfill({status:200,body:'{}'}));
  await ctx.addInitScript(()=>{window.__m={lcp:0,cls:0,tbt:0};new PerformanceObserver(l=>{for(const e of l.getEntries())__m.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)__m.cls+=e.value}).observe({type:'layout-shift',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())__m.tbt+=Math.max(0,e.duration-50)}).observe({type:'longtask',buffered:true});});
  const p=await ctx.newPage();const cdp=await ctx.newCDPSession(p);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
  await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000});await p.waitForTimeout(5000);
  const m=await p.evaluate(()=>({fcp:(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime,...__m,dom:document.getElementsByTagName('*').length}));rows.push(m);await ctx.close()}
 const med=k=>rows.map(r=>r[k]).sort((a,b)=>a-b)[1];out[f]={fcp:Math.round(med('fcp')),lcp:Math.round(med('lcp')),tbt:Math.round(med('tbt')),cls:+med('cls').toFixed(4),dom:med('dom')}}
console.log(JSON.stringify(out));await b.close()})();
