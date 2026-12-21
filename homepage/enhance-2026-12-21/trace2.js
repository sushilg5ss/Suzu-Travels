const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['Pixel 7'],serviceWorkers:'block'});
await ctx.route(/admin-ajax/,r=>r.fulfill({status:200,body:'{}'}));
const p=await ctx.newPage();const c=await ctx.newCDPSession(p);await c.send('Emulation.setCPUThrottlingRate',{rate:4});
await p.addInitScript(()=>{navigator.sendBeacon=()=>true});
const ev=[];c.on('Tracing.dataCollected',d=>ev.push(...d.value));
await c.send('Tracing.start',{categories:'devtools.timeline,disabled-by-default-devtools.timeline,disabled-by-default-devtools.timeline.stack',transferMode:'ReportEvents'});
await p.goto(process.argv[2]||('https://suzutravels.com/?nc='+Date.now()),{waitUntil:'load',timeout:90000}).catch(e=>console.log('goto',e.message));
await p.waitForTimeout(6000);
const done=new Promise(r=>c.once('Tracing.tracingComplete',r));await c.send('Tracing.end');await done;
const t0=Math.min(...ev.filter(e=>e.ts>0).map(e=>e.ts));
for(const e of ev){if((e.name==='Layout'||e.name==='UpdateLayoutTree')&&e.dur>15000){const st=(e.args&&e.args.beginData&&e.args.beginData.stackTrace)||(e.args&&e.args.data&&e.args.data.stackTrace)||[];
const d=e.args&&e.args.beginData||{};
console.log(e.name.padEnd(16),Math.round((e.ts-t0)/1000)+'ms','dur',Math.round(e.dur/1000),'dirty',d.dirtyObjects||'', 'total',d.totalObjects||'', 'elements',(e.args.elementCount||''),'|',st.slice(0,2).map(s=>(s.functionName||'?')+'@'+(s.url||'').split('/').pop().slice(0,30)+':'+s.lineNumber+':'+s.columnNumber).join(' < '))}}
await b.close()})();
