const {chromium,devices}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const f=process.argv[2];const h=fs.readFileSync(f,'utf8');const dev=process.argv[3]||'mobile';
for(let i=0;i<3;i++){const ctx=await b.newContext({...(dev==='mobile'?devices['Pixel 7']:{viewport:{width:1440,height:900}}),serviceWorkers:'block'});
 await ctx.route(u=>/^https:\/\/suzutravels\.com\/(\?|$)/.test(u.toString()),r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
 await ctx.route(/admin-ajax/,r=>r.fulfill({status:200,body:'{}'}));
 await ctx.addInitScript(()=>{window.__s=[];new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)__s.push({t:Math.round(e.startTime),v:+e.value.toFixed(4),src:(e.sources||[]).map(s=>{const n=s.node;let d='?';if(n&&n.nodeType===1){d=n.tagName+(n.id?'#'+n.id:'')+(n.className&&typeof n.className==='string'?'.'+n.className.trim().split(/\s+/).slice(0,2).join('.'):'')}else if(n)d='#text:'+(n.textContent||'').slice(0,30);return d+' '+JSON.stringify([Math.round(s.previousRect.y),Math.round(s.currentRect.y),Math.round(s.previousRect.height),Math.round(s.currentRect.height)])})})}).observe({type:'layout-shift',buffered:true})});
 const p=await ctx.newPage();const cdp=await ctx.newCDPSession(p);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
 await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000});await p.waitForTimeout(6000);
 const s=await p.evaluate(()=>__s);console.log('run',i,'total',s.reduce((a,x)=>a+x.v,0).toFixed(4));s.filter(x=>x.v>0.001).forEach(x=>console.log('  ',x.t,x.v,x.src.join(' | ')));await ctx.close()}
await b.close()})();
