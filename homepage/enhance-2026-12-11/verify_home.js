// Homepage verify (local or live). node verify_home.js <after.html|LIVE> <outdir>
const {chromium,devices}=require('playwright');const fs=require('fs');
const src=process.argv[2]||'LIVE', out=process.argv[3]||'.';
const NEWLINKS=['andaman-tour-package/','lakshadweep-tour-package/','places-to-visit-in-delhi/','sikkim-permit/','pilgrimage-tours/kailash-mansarovar-yatra/','cabs/srinagar-to-pahalgam-taxi/','places-to-visit-in-gangtok/'];
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']}); const res={};
 for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',{...devices['Pixel 7']}]]){
  const ctx=await b.newContext({...opts,serviceWorkers:'block'});
  if(src!=='LIVE'){const html=fs.readFileSync(src,'utf8');
   await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||s.startsWith('https://suzutravels.com/?')||s.startsWith('https://suzutravels.com/#')},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));}
  let leaks=[]; await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')leaks.push((r.request().postData()||'').replace(/-+WebKitFormBoundary\w+/g,'|').replace(/Content-Disposition: form-data; name=/g,'').replace(/\r\n/g,' ').slice(0,120));r.fulfill({status:200,body:'{"success":true}'})});
  await ctx.addInitScript(()=>{navigator.sendBeacon=()=>true;});
  const p=await ctx.newPage(); const errs=[],cons=[];
  p.on('pageerror',e=>errs.push(String(e).slice(0,160))); p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});
  const fresh=async(h='')=>{for(let i=0;i<3;i++){try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}} await p.waitForTimeout(2500);};
  await fresh();
  const r={};
  r.h1=await p.locator('h1').count();
  r.overflow=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  r.tp=await p.evaluate(()=>{const e=document.querySelector('#tp-engine');if(!e)return null;const q=e.getBoundingClientRect();return {top:Math.round(q.top+scrollY),vis:q.height>0&&q.top<innerHeight}});
  await p.screenshot({path:`${out}/${name}-hero.png`});
  try{await p.click('#tpe-go',{timeout:5000});await p.waitForTimeout(1500);
   r.planner=await p.evaluate(()=>{const f=[...document.querySelectorAll('iframe')].map(x=>x.src).find(s=>/plan-your-trip/.test(s));return f?f.replace('https://suzutravels.com',''):location.href.replace('https://suzutravels.com','')});
   await p.keyboard.press('Escape');}catch(e){r.planner='ERR '+e.message.slice(0,80)}
  await fresh();
  try{const bk=p.locator('a.nz-btn[href="#hero-search"]').first(); await bk.click({timeout:5000}); await p.waitForTimeout(1200);
   r.book=await p.evaluate(()=>{const e=document.querySelector('#hero-search');const w=e&&e.closest('.hero-search-wrapper');return !!(w&&w.classList.contains('active'))||!!(e&&e.getBoundingClientRect().height>100)}); await p.keyboard.press('Escape');}catch(e){r.book='ERR '+e.message.slice(0,80)}
  await fresh();
  try{await p.locator('#tour-packages').scrollIntoViewIfNeeded(); await p.waitForTimeout(800);
   await p.click('#tour-packages .nz-reg[data-r="ladakh"]'); await p.waitForTimeout(600);
   r.ladakh=await p.evaluate(()=>[...document.querySelectorAll('#tour-packages .nz-card')].filter(c=>c.offsetParent).length);
   await p.locator('#tour-packages .nz-card:visible').first().locator('button,.nz-open').first().click(); await p.waitForTimeout(1200);
   r.sheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');const m=s&&s.querySelector('.nz-pm');if(m)m.open=true;return s?{open:s.getBoundingClientRect().height>200&&getComputedStyle(s).visibility!=='hidden',wa:s.querySelectorAll('a[href*="wa.me"],a[href*="whatsapp"]').length,hash:location.hash.slice(0,30),prm:!!m,prmText:m?m.textContent.replace(/\s+/g,' ').slice(0,400):null,prmLinks:m?[...m.querySelectorAll('a')].map(a=>Math.round(a.getBoundingClientRect().height)):null,rd:!!s.querySelector('.nz-rd')}:null});
   await p.locator('#nz-sheet .nz-pm').scrollIntoViewIfNeeded().catch(()=>{}); await p.waitForTimeout(300);
   await p.screenshot({path:`${out}/${name}-sheet.png`}); await p.keyboard.press('Escape'); await p.waitForTimeout(500);}catch(e){r.sheet='ERR '+e.message.slice(0,100)}
  r.deep={};
  for(const sl of ['winter-spiti']){
   await fresh('#trip='+sl); await p.waitForTimeout(1200);
   r.deep[sl]=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');const m=s&&s.querySelector('.nz-pm');if(m)m.open=true;return {open:!!s&&s.getBoundingClientRect().height>200,prm:m?m.textContent.replace(/\s+/g,' ').slice(0,420):false}});
   if(sl==='winter-spiti'){await p.locator('#nz-sheet .nz-pm').scrollIntoViewIfNeeded().catch(()=>{});await p.screenshot({path:`${out}/${name}-spiti.png`});}
  }
  await fresh();
  r.links=await p.evaluate(L=>L.map(u=>document.querySelectorAll('a[href="https://suzutravels.com/'+u+'"]').length),NEWLINKS);
  try{const c=p.locator('#nz-pop .nz-pop-g2 a').first(); await c.scrollIntoViewIfNeeded(); await p.waitForTimeout(500); r.popNew=await c.isVisible();
   r.popSmall=await p.evaluate(()=>[...document.querySelectorAll('#nz-pop a')].filter(a=>a.getBoundingClientRect().height<44&&a.offsetParent).length);
   r.pop2=await p.evaluate(()=>{const g=document.querySelector('#nz-pop .nz-pop-g2');const a=[...g.querySelectorAll('a')];return {n:a.length,cols:getComputedStyle(g).gridTemplateColumns.split(' ').length,minH:Math.min(...a.map(x=>Math.round(x.getBoundingClientRect().height))),pr:[...new Set(a.map(x=>x.querySelector('.pr').textContent))],spiti:[...document.querySelectorAll('#nz-pop .nz-pop-c')].find(x=>/Spiti/.test(x.textContent)).querySelector('.pr').textContent,intro:document.querySelector('#nz-pop .nz-head p').textContent.match(/checked[^)]*/)[0],secH:Math.round(document.querySelector('#nz-pop').getBoundingClientRect().height)}}); await p.locator('#nz-pop').screenshot({path:`${out}/${name}-pop.png`});}catch(e){r.popNew='ERR '+e.message.slice(0,80)}
  r.fold=await p.evaluate(()=>{const d=[...document.querySelectorAll('details.nz-xm')].find(x=>/North, West/.test(x.querySelector('summary').textContent));if(!d)return null;d.open=true;const a=[...d.querySelectorAll('a')];return {sum:d.querySelector('summary').textContent.trim(),n:a.length,minH:Math.min(...a.map(x=>Math.round(x.getBoundingClientRect().height)))}});
  r.ksColor=await p.evaluate(()=>{const e=document.querySelector('#nz-hk-ks dt');return e?getComputedStyle(e).color:null});
  try{await p.locator('details.nz-xm:has-text("North, West & Central")').scrollIntoViewIfNeeded();await p.waitForTimeout(400);await p.locator('details.nz-xm:has-text("North, West & Central")').screenshot({path:`${out}/${name}-east.png`});}catch(e){}
  r.overflow2=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  r.errors=[...new Set(errs)]; r.console=[...new Set(cons)].slice(0,6); r.leadPosts=leaks;
  res[name]=r; await ctx.close();
 }
 console.log(JSON.stringify(res,null,1)); await b.close();
})();
