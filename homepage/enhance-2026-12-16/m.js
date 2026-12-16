const {chromium,devices}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const f=process.argv[2],tag=process.argv[3];
for(const loc of ['en-IN','de-DE','he-IL']){const c=await b.newContext({...devices['Pixel 7'],locale:loc,serviceWorkers:'block'});const p=await c.newPage();const posts=[];
if(f!=='LIVE'){const html=fs.readFileSync(f,'utf8');await c.route(u=>u.toString().startsWith('https://suzutravels.com/?'),r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
await c.route(/\/nz\/fonts\//,r=>{const x='build/nz/fonts/'+r.request().url().split('/').pop();fs.existsSync(x)?r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(x)}):r.continue()});}
await c.route(/admin-ajax/,r=>{posts.push(r.request().method()+' '+(r.request().postData()||r.request().url()).slice(0,200));r.fulfill({status:200,body:'{}'})});
await p.addInitScript(()=>{navigator.sendBeacon=()=>true});
await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000});await p.waitForTimeout(2500);
if(loc==='en-IN'){for(const [i,sel] of ['#nz-pop .nz-pop-g2','#nz-pop .nz-pop-rows','.nz-marquee'].entries()){await p.locator(sel).first().evaluate(e=>e.scrollIntoView({block:'start'}));await p.waitForTimeout(400);await p.locator(sel).first().evaluate(e=>{e.scrollIntoView({block:'start'});scrollBy(0,-120)});await p.waitForTimeout(1300);await p.screenshot({path:`shots/${tag}-v${i}.png`})}}
await p.evaluate(()=>{document.querySelector('#nz-lang').scrollIntoView()});await p.waitForTimeout(600);await p.evaluate(()=>{document.querySelector('#nz-lang').scrollIntoView()});await p.waitForTimeout(1200);await p.screenshot({path:`shots/${tag}-${loc}.png`});
console.log(loc,await p.evaluate(()=>[[...document.querySelectorAll('#nz-lang details[open]')].map(d=>d.lang).join(),document.documentElement.scrollWidth-innerWidth]),posts);
await c.close()}await b.close()})()
