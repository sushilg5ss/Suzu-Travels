// node verify28.js <after.html|LIVE> <outdir> [iso-date]
const {chromium,devices}=require('playwright');const fs=require('fs');
const src=process.argv[2],out=process.argv[3],date=process.argv[4]||null;fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const res={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
 const ctx=await b.newContext({...opts,serviceWorkers:'block'});
 if(src!=='LIVE'){const h=fs.readFileSync(src,'utf8');
  await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||/^https:\/\/suzutravels\.com\/[?#]/.test(s)},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));}
 const posts=[];await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')posts.push((r.request().postData()||'').slice(0,90));r.fulfill({status:200,body:'{"success":true}'})});
 await ctx.addInitScript(d=>{navigator.sendBeacon=()=>true;
  if(d){const off=new Date(d).getTime()-Date.now(),O=Date;window.Date=class extends O{constructor(...a){a.length?super(...a):super(O.now()+off)}static now(){return O.now()+off}}}},date);
 const p=await ctx.newPage();const errs=[],cons=[],bad=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});p.on('response',r=>{if(r.status()>=400&&/suzutravels/.test(r.url()))bad.push(r.status()+' '+r.url())});
 const fresh=async(h='')=>{for(let i=0;i<3;i++)try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}await p.waitForTimeout(3000)};
 const ov=()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 const r={};await fresh();
 r.h1=await p.locator('h1').count();r.overflow=await ov();
 r.keep=await p.evaluate(()=>['himachal-weather','nzw-js','sbx','sbx-js','tp-engine','tp-engine-js','nz-sa-loader','nz-webmcp-js','nz-data','nz-lw','nz-pop','nz-sheet'].filter(i=>!document.getElementById(i)));
 r.tp=await p.evaluate(()=>{const q=document.querySelector('#tp-engine').getBoundingClientRect();return q.height>0&&q.top<innerHeight});
 // long weekends
 const lw=()=>p.evaluate(()=>{const t=document.querySelector('#nz-lw [role=tab][aria-selected=true]'),pn=document.getElementById(t.getAttribute('aria-controls'));
   return {tab:t.querySelector('b').textContent,priced:pn.getAttribute('data-pr'),rows:[...pn.querySelectorAll('[data-lw-trip]')].map(a=>a.dataset.lwTrip+' '+a.querySelector('.p').innerText.replace(/\n/g,' '))}});
 await p.evaluate(()=>document.querySelector('#nz-lw').scrollIntoView({block:'start'}));await p.waitForTimeout(2200);
 r.lwFirst=await lw();r.lwTabs=await p.evaluate(()=>[...document.querySelectorAll('#nz-lw [role=tab]')].filter(t=>!t.hidden).length);
 await p.screenshot({path:`${out}/${name}-lw.png`});
 r.lwTaps={};
 for(const id of ['nz-lw-t2','nz-lw-t3','nz-lw-t7','nz-lw-t9']){const vis=await p.evaluate(i=>!document.getElementById(i).hidden,id);if(!vis)continue;await p.click('#'+id);await p.waitForTimeout(500);r.lwTaps[id]=await lw();if(id==='nz-lw-t2')await p.screenshot({path:`${out}/${name}-lw-lohri.png`})}
 r.lwMinTap=await p.evaluate(()=>Math.round(Math.min(...[...document.querySelectorAll('#nz-lw a,#nz-lw button')].filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect().height))));
 r.overflowLw=await ov();
 // open Manali from the Lohri tab -> sheet with Lohri date rate
 if(r.lwTaps['nz-lw-t2']){await p.click('#nz-lw-t2');await p.waitForTimeout(300);await p.click('#nz-lw-p2 [data-lw-trip="manali-chandigarh"]');await p.waitForTimeout(1500);
  r.lwSheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return {open:!s.hidden&&s.getBoundingClientRect().height>200,hash:location.hash,title:(s.querySelector('h2,h3')||{}).textContent,wa:s.querySelectorAll('a[href*="wa.me"]').length,price:(s.innerText.match(/₹[\d,]+/)||[''])[0]}});
  await p.screenshot({path:`${out}/${name}-lw-sheet.png`});}
 // explorer basics
 await fresh();
 try{await p.locator('#tour-packages').scrollIntoViewIfNeeded();await p.waitForTimeout(600);await p.click('#tour-packages .nz-reg[data-r="himachal"]');await p.waitForTimeout(500);
  r.him=await p.evaluate(()=>document.querySelector('#nz-count').textContent);
  await p.click('#tour-packages .nz-card .nz-open, #tour-packages .nz-card a[data-open]',{timeout:5000});await p.waitForTimeout(1500);
  r.sheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return {open:!s.hidden,title:(s.querySelector('h2,h3')||{}).textContent,wa:s.querySelectorAll('a[href*="wa.me"]').length,price:(s.innerText.match(/₹[\d,]+/)||[''])[0]}});
 }catch(e){r.explorer='ERR '+e.message.slice(0,100)}
 await fresh();
 try{await p.click('#tpe-go',{timeout:5000});await p.waitForTimeout(1500);r.planner=await p.evaluate(()=>([...document.querySelectorAll('iframe')].map(x=>x.src).find(s=>/plan-your-trip/.test(s))||location.href).replace('https://suzutravels.com','').slice(0,60))}catch(e){r.planner='ERR '+e.message.slice(0,80)}
 await fresh();try{await p.locator('a.nz-btn[href="#hero-search"]').first().click({timeout:5000});await p.waitForTimeout(1200);r.book=await p.evaluate(()=>{const e=document.querySelector('#hero-search'),w=e&&e.closest('.hero-search-wrapper');return !!(w&&w.classList.contains('active'))||!!(e&&e.getBoundingClientRect().height>100)})}catch(e){r.book='ERR '+e.message.slice(0,60)}
 r.overflowEnd=await ov();
 r.errors=[...new Set(errs)];r.console=[...new Set(cons)].slice(0,5);r.bad=[...new Set(bad)].slice(0,6);r.posts=posts;res[name]=r;await ctx.close()}
console.log(JSON.stringify(res,null,1));await b.close()})();
