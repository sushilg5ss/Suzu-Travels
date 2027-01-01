const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const slug of process.argv.slice(2)){
const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const p=await c.newPage();
await p.goto(`https://suzutravels.com/adventure/${slug}/`,{waitUntil:'load',timeout:90000});
const H=await p.evaluate(()=>document.body.scrollHeight);
for(let y=0;y<H;y+=400){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(250);}
await p.waitForTimeout(2000);
const r=await p.evaluate(()=>{const imgs=[...document.querySelectorAll('.sza img')];return {n:imgs.length,unloaded:imgs.filter(i=>!(i.complete&&i.naturalWidth>0)).map(i=>(i.currentSrc||i.src||i.dataset.src||'').slice(-70))}});
console.log(slug,JSON.stringify(r));
await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(500);
await p.screenshot({path:`m2_${slug}.png`,fullPage:true});await c.close();}
await b.close();})();
