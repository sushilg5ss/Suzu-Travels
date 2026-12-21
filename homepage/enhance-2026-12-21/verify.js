// node verify.js <after.html|LIVE> <outdir> [iso-date]
const {chromium,devices}=require('playwright');const fs=require('fs'),path=require('path');
const src=process.argv[2],out=process.argv[3],date=process.argv[4];
(async()=>{const b=await chromium.launch();const res={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
 const ctx=await b.newContext({...opts,serviceWorkers:'block',acceptDownloads:true});
 if(src!=='LIVE'){const h=fs.readFileSync(src,'utf8');
  await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||/^https:\/\/suzutravels\.com\/[?#]/.test(s)},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
  await ctx.route(/\/nz\/js\//,r=>{const f=path.join(__dirname,'nz/js',new URL(r.request().url()).pathname.split('/').pop());fs.existsSync(f)?r.fulfill({status:200,contentType:'application/javascript; charset=utf-8',body:fs.readFileSync(f)}):r.continue()});}
 const posts=[];await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')posts.push((r.request().postData()||'').slice(0,90));r.fulfill({status:200,body:'{"success":true}'})});
 await ctx.addInitScript(d=>{navigator.sendBeacon=()=>true;window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.__cls+=e.value})).observe({type:'layout-shift',buffered:true});
  if(d){const off=new Date(d).getTime()-Date.now(),O=Date;window.Date=class extends O{constructor(...a){a.length?super(...a):super(O.now()+off)}static now(){return O.now()+off}}}},date||null);
 const p=await ctx.newPage();const errs=[],cons=[],bad=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});p.on('response',r=>{if(r.status()>=400&&/suzutravels/.test(r.url()))bad.push(r.status()+' '+r.url())});
 const fresh=async(h='')=>{for(let i=0;i<3;i++)try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}await p.waitForTimeout(2500)};
 const r={};await fresh();
 r.cls=await p.evaluate(()=>+__cls.toFixed(4));r.h1=await p.locator('h1').count();const ov=()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);r.overflow=await ov();
 r.keep=await p.evaluate(()=>['himachal-weather','nzw-js','sbx','sbx-js','tp-engine','tp-engine-js','nz-ap-loader','nz-sa-loader','nz-webmcp-js','nz-data'].filter(i=>!document.getElementById(i)));
 r.tp=await p.evaluate(()=>{const q=document.querySelector('#tp-engine').getBoundingClientRect();return q.height>0&&q.top<innerHeight});
 r.sb=await p.evaluate(()=>document.querySelector('#nz-sb').innerText.slice(0,120).replace(/\n/g,' | '));r.ny=await p.evaluate(()=>!document.querySelector('#nz-ny').hidden);
 const L=p.locator('#nz-lw');await L.scrollIntoViewIfNeeded();await p.waitForTimeout(700);
 r.lw=await p.evaluate(()=>{const R=document.querySelector('#nz-lw'),v=[...R.querySelectorAll('[role=tab]')].filter(t=>!t.hidden);return {tabs:v.length,first:v[0]&&v[0].innerText.replace(/\n/g,' | '),panels:[...R.querySelectorAll('[role=tabpanel]')].filter(x=>!x.hidden).length,wa:R.querySelectorAll('a[href*="wa.me"]').length,h:R.offsetHeight}});
 await L.screenshot({path:`${out}/${name}-lw.png`});
 const tabs=p.locator('#nz-lw [role=tab]:visible');const n=await tabs.count();r.panelsOv=[];
 for(let i=0;i<n;i++){await tabs.nth(i).click();await p.waitForTimeout(350);const q=await p.evaluate(()=>{const R=document.querySelector('#nz-lw');const P=[...R.querySelectorAll('[role=tabpanel]')].filter(x=>!x.hidden);const c=[...P[0].querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className||e.tagName);return [P.length,c.join()]});if(q[0]!==1||q[1])r.panelsOv.push([i,...q]);if([3,4].includes(i))await L.screenshot({path:`${out}/${name}-lw${i}.png`})}
 r.minTap=await p.evaluate(()=>[...document.querySelectorAll('#nz-lw a,#nz-lw button')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<44).map(e=>e.innerText+' '+e.getBoundingClientRect().height));
 await tabs.first().focus();await p.keyboard.press('End');r.keyEnd=await p.evaluate(()=>document.activeElement.innerText.replace(/\n/g,' | '));await p.keyboard.press('Home');
 try{const rd=p.locator('#nz-lw [role=tab]',{hasText:'Republic'});await rd.click();r.waText=await p.evaluate(()=>decodeURIComponent([...document.querySelectorAll('#nz-lw a[href*="wa.me"]')].find(a=>a.offsetParent).href));
  const [d]=await Promise.all([p.waitForEvent('download',{timeout:8000}),p.locator('#nz-lw [data-lw-ics]:visible').click()]);r.ics=d.suggestedFilename()+' '+fs.readFileSync(await d.path(),'utf8').split('\r\n').slice(6,9).join(' ');
  const price=await p.locator('#nz-lw [data-lw-trip=chandigarh-shimla]:visible b').innerText();await p.locator('#nz-lw [data-lw-trip=chandigarh-shimla]:visible').click();await p.waitForTimeout(1800);
  const sheet=()=>p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return {open:!s.hidden&&s.getBoundingClientRect().height>200,foot:(s.querySelector('.nz-foot,[class*=foot]')||s).innerText.slice(0,80).replace(/\n/g,' '),wa:s.querySelectorAll('a[href*="wa.me"]').length}});
  r.sheetJan=[price,await sheet()];await p.screenshot({path:`${out}/${name}-sheet.png`});await p.keyboard.press('Escape');await p.waitForTimeout(600);
  await p.locator('#nz-lw [role=tab]',{hasText:'Holi'}).click();const p2=await p.locator('#nz-lw [data-lw-trip=magical-kashmir]:visible b').innerText();await p.locator('#nz-lw [data-lw-trip=magical-kashmir]:visible').click();await p.waitForTimeout(1500);r.sheetMar=[p2,await sheet()];await p.keyboard.press('Escape');await p.waitForTimeout(500)}catch(e){r.lwErr=e.message.slice(0,200)}
 await p.evaluate(()=>document.querySelector('#nz-toolkit').scrollIntoView());await p.waitForTimeout(900);await p.click('#nz-tk-t-fest');await p.waitForTimeout(400);r.fest=await p.evaluate(()=>[...document.querySelectorAll('#nz-tk-fl a')].slice(0,6).map(a=>a.innerText.replace(/\n/g,' ').slice(0,60)));
 await p.locator('#nz-toolkit').screenshot({path:`${out}/${name}-fest.png`});
 r.overflow2=await ov();await fresh();
 try{await p.click('#tpe-go',{timeout:5000});await p.waitForTimeout(1500);r.planner=await p.evaluate(()=>([...document.querySelectorAll('iframe')].map(x=>x.src).find(s=>/plan-your-trip/.test(s))||location.href).replace('https://suzutravels.com','').slice(0,60))}catch(e){r.planner='ERR '+e.message.slice(0,80)}
 await fresh();try{await p.locator('a.nz-btn[href="#hero-search"]').first().click({timeout:5000});await p.waitForTimeout(1200);r.book=await p.evaluate(()=>{const e=document.querySelector('#hero-search'),w=e&&e.closest('.hero-search-wrapper');return !!(w&&w.classList.contains('active'))||!!(e&&e.getBoundingClientRect().height>100)})}catch(e){r.book='ERR'}
 await fresh();try{await p.locator('#tour-packages').scrollIntoViewIfNeeded();await p.waitForTimeout(800);await p.click('#tour-packages .nz-reg[data-r="ladakh"]');await p.waitForTimeout(600);r.ladakh=await p.evaluate(()=>[...document.querySelectorAll('#tour-packages .nz-card')].filter(c=>c.offsetParent).length);
  await p.locator('#tour-packages .nz-card:visible').first().locator('[data-open]').first().click();await p.waitForTimeout(1200);r.sheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return [s.getBoundingClientRect().height>200,s.querySelectorAll('a[href*="wa.me"]').length,location.hash]})}catch(e){r.sheet='ERR '+e.message.slice(0,90)}
 await fresh('#trip-mussoorie');r.deep=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return !s.hidden&&/Mussoorie/.test(s.innerText)});
 r.errors=[...new Set(errs)];r.console=[...new Set(cons)].slice(0,5);r.bad=[...new Set(bad)].slice(0,6);r.posts=posts;res[name]=r;await ctx.close()}
console.log(JSON.stringify(res,null,1));await b.close()})();
