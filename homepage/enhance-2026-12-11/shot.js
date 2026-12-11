const {chromium,devices}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const html=fs.readFileSync(process.argv[2],'utf8');
for(const [n,o] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',{...devices['Pixel 7']}]]){
const c=await b.newContext({...o,serviceWorkers:'block'});
await c.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||s.startsWith('https://suzutravels.com/?')},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
await c.route(/admin-ajax\.php/,r=>r.fulfill({status:200,body:'{}'}));
const p=await c.newPage();await p.goto('https://suzutravels.com/?nc='+Date.now(),{waitUntil:'load',timeout:90000});await p.waitForTimeout(2000);
await p.evaluate(()=>document.querySelector('.nz-pop-sh').scrollIntoView({block:'start'}));await p.evaluate(()=>scrollBy(0,-120));await p.waitForTimeout(800);
await p.screenshot({path:process.argv[3]+'/'+n+'-pop2.png'});
await p.evaluate(()=>{const d=[...document.querySelectorAll('details.nz-xm')].find(x=>/North, West/.test(x.textContent));d.open=true;d.scrollIntoView({block:'start'});scrollBy(0,-100)});await p.waitForTimeout(600);
await p.screenshot({path:process.argv[3]+'/'+n+'-fold.png'});await c.close();}
await b.close();})();
