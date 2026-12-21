// node lab21.js N vp file1 file2 ...   (local html served as https://suzutravels.com/?..., /nz/fonts/* from fontdir if present)
const {chromium,devices}=require('playwright');const fs=require('fs'),path=require('path');
const N=+process.argv[2],vp=process.argv[3],files=process.argv.slice(4),FD='/home/claude/suzu-travels/homepage/enhance-2026-12-21/nz/fonts';
(async()=>{const R={};for(let k=0;k<N;k++)for(const f of files){const b=await chromium.launch();
const ctx=await b.newContext(vp==='m'?{...devices['Pixel 7'],serviceWorkers:'block'}:{viewport:{width:1440,height:900},serviceWorkers:'block'});const h=fs.readFileSync(f,'utf8');
await ctx.route(u=>u.toString().startsWith('https://suzutravels.com/?'),r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
await ctx.route(/\/nz\/fonts\/(Sora|PJS)-/,r=>{const x=path.join(FD,new URL(r.request().url()).pathname.split('/').pop());r.fulfill({status:200,contentType:'font/woff2',headers:{'access-control-allow-origin':'*','cache-control':'max-age=31536000'},body:fs.readFileSync(x)})});
await ctx.route(/admin-ajax/,r=>r.fulfill({status:200,body:'{}'}));const p=await ctx.newPage();let tot=0,fk=0,fl=[];const t0=Date.now();
p.on('requestfinished',async r=>{try{const z=(await r.sizes()).responseBodySize;tot+=z;if(/woff2/.test(r.url())){fk+=z;fl.push(Date.now()-t0)}}catch(e){}});
const c=await ctx.newCDPSession(p);if(vp==='m')await c.send('Emulation.setCPUThrottlingRate',{rate:4});
const ev=[];c.on('Tracing.dataCollected',d=>ev.push(...d.value));await c.send('Tracing.start',{categories:'devtools.timeline',transferMode:'ReportEvents'});
await p.addInitScript(()=>{navigator.sendBeacon=()=>true;window.__lt=0;window.__lcp=0;window.__cls=0;const o=(t,f)=>new PerformanceObserver(l=>l.getEntries().forEach(f)).observe({type:t,buffered:true});o('longtask',e=>window.__lt+=Math.max(0,e.duration-50));o('largest-contentful-paint',e=>window.__lcp=e.startTime);o('layout-shift',e=>{if(!e.hadRecentInput)window.__cls+=e.value});document.fonts.ready.then(()=>window.__fr=performance.now())});
try{await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000})}catch(e){}await p.waitForTimeout(5000);
const m=await p.evaluate(()=>({lcp:__lcp,cls:__cls,lt:__lt,fr:window.__fr||0,fcp:(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime||0}));
const done=new Promise(r=>c.once('Tracing.tracingComplete',r));await c.send('Tracing.end');await done;
const L=ev.filter(e=>e.name==='Layout'&&e.dur);m.layout=L.reduce((a,e)=>a+e.dur/1000,0);m.style=ev.filter(e=>e.name==='UpdateLayoutTree'&&e.dur).reduce((a,e)=>a+e.dur/1000,0);
m.full=L.filter(e=>e.args&&e.args.beginData&&e.args.beginData.totalObjects>400&&e.args.beginData.dirtyObjects>0.8*e.args.beginData.totalObjects).length;
m.kb=tot/1024;m.fontkb=fk/1024;m.fontLast=Math.max(0,...fl);(R[f]=R[f]||[]).push(m);await b.close()}
for(const k in R){const med=x=>{const a=R[k].map(m=>m[x]).sort((a,b)=>a-b);return a[a.length>>1]};console.log(vp,path.basename(path.dirname(k))+'/'+path.basename(k),'FCP',Math.round(med('fcp')),'LCP',Math.round(med('lcp')),'TBT~',Math.round(med('lt')),'CLS',med('cls').toFixed(4),'layout',Math.round(med('layout')),'style',Math.round(med('style')),'fullRelayouts',med('full'),'fontsReady',Math.round(med('fr')),'fontKB',Math.round(med('fontkb')),'KB',Math.round(med('kb')))}})()
