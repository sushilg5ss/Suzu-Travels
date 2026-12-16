// node verify.js <after.html|LIVE> <outdir>  — 14 Dec 2026 homepage checks (icons subset + standard)
const {chromium,devices}=require('playwright');const fs=require('fs');const path=require('path');
const src=process.argv[2]||'LIVE', out=process.argv[3]||'.';
const FONTDIR=path.join(__dirname,'build/nz/fonts');
(async()=>{
 const b=await chromium.launch(); const res={};
 for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',{...devices['Pixel 7']}]]){
  const ctx=await b.newContext({...opts,serviceWorkers:'block'});
  if(src!=='LIVE'){const html=fs.readFileSync(src,'utf8');
   await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||s.startsWith('https://suzutravels.com/?')||s.startsWith('https://suzutravels.com/#')},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
   await ctx.route(/\/nz\/fonts\/[^?]+\.woff2/,r=>{const f=path.join(FONTDIR,new URL(r.request().url()).pathname.split('/').pop());if(fs.existsSync(f))r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(f)});else r.fulfill({status:404,body:''})});}
  let leaks=[]; await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')leaks.push((r.request().postData()||'').slice(0,160));r.fulfill({status:200,body:'{"success":true}'})});
  await ctx.addInitScript(()=>{navigator.sendBeacon=()=>true;window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.__cls+=e.value})).observe({type:'layout-shift',buffered:true});});
  const p=await ctx.newPage(); const errs=[],cons=[],cdn=[],ph=[],fr=[];
  p.on('pageerror',e=>errs.push(String(e).slice(0,160))); p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});
  p.on('request',r=>{const u=r.url();if(r.resourceType()==='font'||/fonts\.googleapis/.test(u))fr.push(u.split('/').slice(-2).join('/'));if(/phosphor-icons/.test(u))cdn.push(u.split('/src/')[1]||u);if(/\/nz\/ph\//.test(u))ph.push(u.split('/nz/ph/')[1])});
  const fresh=async(h='')=>{for(let i=0;i<3;i++){try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}} await p.waitForTimeout(2500);};
  await fresh();
  const r={};
  r.clsLoad=await p.evaluate(()=>+window.__cls.toFixed(4));
  r.h1=await p.locator('h1').count();
  r.overflow=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  r.tp=await p.evaluate(()=>{const e=document.querySelector('#tp-engine');if(!e)return null;const q=e.getBoundingClientRect();return {top:Math.round(q.top+scrollY),vis:q.height>0&&q.top<innerHeight}});
  // icons: before any interaction
  const iconState=()=>p.evaluate(async()=>{await document.fonts.ready;const fams={};document.fonts.forEach(f=>{if(/Phosphor/.test(f.family))fams[f.family.replace(/"/g,'')]=f.status});
    const els=[...document.querySelectorAll('.ph,.ph-bold,.ph-fill')];const vis=els.filter(e=>e.offsetParent);
    const noGlyph=vis.filter(e=>{const c=getComputedStyle(e,'::before').content;return !c||c==='none'||c==='normal'}).map(e=>e.className).slice(0,5);
    const zero=vis.filter(e=>e.getBoundingClientRect().width<1).map(e=>e.className).slice(0,5);
    return {n:els.length,visible:vis.length,noGlyph,zeroWidth:zero,fonts:fams}});
  r.iconsNoInteraction=await iconState();
  await p.screenshot({path:`${out}/${name}-top.png`});
  try{const f=p.locator('footer').first();await f.scrollIntoViewIfNeeded();await p.waitForTimeout(800);await p.screenshot({path:`${out}/${name}-footer.png`});}catch(e){}
  await p.mouse.move(200,200); await p.evaluate(()=>scrollBy(0,400)); await p.waitForTimeout(9500);
  r.iconsAfterInteraction=await iconState();
  r.cdnRequests=[...cdn]; r.subsetRequests=[...new Set(ph)];
  await fresh('#nz-explore');
  r.tiro=await p.evaluate(async()=>{await document.fonts.ready;const f=[];document.fonts.forEach(x=>{if(/Tiro/.test(x.family))f.push(x.status)});return {faces:f,link:document.querySelectorAll('link[href*="Tiro"]').length}});
  r.fontReq=[...new Set(fr)];
  await p.locator('#nz-explore').scrollIntoViewIfNeeded();await p.waitForTimeout(600);
  await p.locator('#nz-explore .nz-head').screenshot({path:`${out}/${name}-exhead.png`});
  await p.click('.nz-lang-jump');await p.waitForTimeout(900);
  r.lang=await p.evaluate(()=>{const b=document.querySelector('#nz-lang');const q=b.getBoundingClientRect();return {top:Math.round(q.top),folds:b.querySelectorAll('details').length,links:b.querySelectorAll('a').length,open:[...b.querySelectorAll('details[open]')].map(d=>d.lang)}});
  await p.locator('#nz-lang').screenshot({path:`${out}/${name}-lang.png`});
  for(const l of ['de','he'])await p.evaluate(l=>document.querySelector('#nz-lang details[lang='+l+']').open=true,l);
  await p.waitForTimeout(400);await p.locator('#nz-lang').screenshot({path:`${out}/${name}-lang-open.png`});
  r.minTap=await p.evaluate(()=>Math.round(Math.min(...[...document.querySelectorAll('#nz-lang details[open] a,#nz-lang summary,.nz-lang-jump')].map(a=>a.getBoundingClientRect().height))*10)/10);
  r.overflowLang=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  await p.locator('#nz-pop').scrollIntoViewIfNeeded();await p.waitForTimeout(400);await p.locator('#nz-pop').screenshot({path:`${out}/${name}-pop.png`});
  await p.locator('.nz-marquee').first().scrollIntoViewIfNeeded().catch(()=>{});await p.waitForTimeout(500);await p.screenshot({path:`${out}/${name}-marquee.png`});
  await fresh();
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
   await p.locator('#tour-packages').screenshot({path:`${out}/${name}-explorer.png`}).catch(()=>{});
   await p.locator('#tour-packages .nz-card:visible').first().locator('button,.nz-open').first().click(); await p.waitForTimeout(1200);
   r.sheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return s?{open:s.getBoundingClientRect().height>200&&getComputedStyle(s).visibility!=='hidden',wa:s.querySelectorAll('a[href*="wa.me"],a[href*="whatsapp"]').length,hash:location.hash.slice(0,30)}:null});
   await p.screenshot({path:`${out}/${name}-sheet.png`}); await p.keyboard.press('Escape'); await p.waitForTimeout(500);}catch(e){r.sheet='ERR '+e.message.slice(0,100)}
  r.overflow2=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  r.errors=[...new Set(errs)]; r.console=[...new Set(cons)].slice(0,6); r.leadPosts=leaks;
  res[name]=r; await ctx.close();
 }
 console.log(JSON.stringify(res,null,1)); await b.close();
})();
