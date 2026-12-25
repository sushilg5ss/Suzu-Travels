// node verify25.js <after.html|LIVE> <outdir> [iso-date] [trips.json]
const {chromium,devices}=require('playwright');const fs=require('fs');
const src=process.argv[2],out=process.argv[3],date=process.argv[4]||null,tj=process.argv[5];
fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const res={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
 const ctx=await b.newContext({...opts,serviceWorkers:'block'});
 if(src!=='LIVE'){const h=fs.readFileSync(src,'utf8');
  await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||/^https:\/\/suzutravels\.com\/[?#]/.test(s)},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));}
 if(tj)await ctx.route(/suzu-nz-trips\.json/,r=>r.fulfill({status:200,contentType:'application/json',body:fs.readFileSync(tj)}));
 const posts=[];await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')posts.push((r.request().postData()||'').slice(0,90));r.fulfill({status:200,body:'{"success":true}'})});
 await ctx.addInitScript(d=>{navigator.sendBeacon=()=>true;window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.__cls+=e.value})).observe({type:'layout-shift',buffered:true});
  if(d){const off=new Date(d).getTime()-Date.now(),O=Date;window.Date=class extends O{constructor(...a){a.length?super(...a):super(O.now()+off)}static now(){return O.now()+off}}}},date);
 const p=await ctx.newPage();const errs=[],cons=[],bad=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});p.on('response',r=>{if(r.status()>=400&&/suzutravels/.test(r.url()))bad.push(r.status()+' '+r.url())});
 const fresh=async(h='')=>{for(let i=0;i<3;i++)try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}await p.waitForTimeout(2500)};
 const ov=()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 const r={};await fresh();
 r.cls=await p.evaluate(()=>+__cls.toFixed(4));r.h1=await p.locator('h1').count();r.overflow=await ov();
 r.keep=await p.evaluate(()=>['himachal-weather','nzw-js','sbx','sbx-js','tp-engine','tp-engine-js','nz-sa-loader','nz-webmcp-js','nz-data','nz-pass','nz-lw','nz-ny','nz-jf','nz-pop'].filter(i=>!document.getElementById(i)));
 r.chip=await p.evaluate(()=>{const c=document.getElementById('nzw-chip');return c?c.textContent.slice(0,40):null});
 r.tp=await p.evaluate(()=>{const q=document.querySelector('#tp-engine').getBoundingClientRect();return q.height>0&&q.top<innerHeight});
 r.ny=await p.evaluate(()=>!document.querySelector('#nz-ny').hidden);
 r.jf=await p.evaluate(()=>{const x=document.querySelector('#nz-jf');return {shown:!x.hidden&&x.getBoundingClientRect().height>0,title:x.querySelector('.nz-jf-t').textContent,btn:x.querySelector('.nz-jf-go').textContent,links:x.querySelectorAll('a').length,fit:(()=>{const R=x.getBoundingClientRect();return R.right<=innerWidth+1&&[...x.querySelectorAll('.nz-ny-s,.nz-jf-act a,.nz-jf-act button')].every(e=>e.getBoundingClientRect().right<=R.right+1)})(),minTap:Math.round(Math.min(...[...x.querySelectorAll('a,button')].map(e=>e.getBoundingClientRect().height).filter(h=>h>0)))}});
 r.counts=await p.evaluate(()=>[...document.querySelectorAll('.nz-reg')].map(b=>b.dataset.r+'='+b.querySelector('.n').textContent).join(' '));
 r.count=await p.evaluate(()=>document.querySelector('#nz-count').textContent);
 r.tk=await p.evaluate(()=>[...document.querySelectorAll('#nz-tk-trip option')].slice(0,4).map(o=>o.textContent).join(' | '));
 r.pop=await p.evaluate(()=>{const a=document.querySelector('#nz-pop a[href="https://suzutravels.com/himachal-tour-packages/"]');return a&&a.innerText.replace(/\n/g,' | ')});
 if(await p.evaluate(()=>!document.querySelector('#nz-jf').hidden)){
  await p.evaluate(()=>document.querySelector('#nz-jf').scrollIntoView({block:'center'}));await p.waitForTimeout(500);await p.screenshot({path:`${out}/${name}-jf.png`});
  await p.click('#nz-jf .nz-jf-go');await p.waitForTimeout(900);
  r.jfFilter=await p.evaluate(()=>({snow:document.querySelector('.nz-chip[data-v="snow"]').getAttribute('aria-pressed'),month:document.querySelector('#nz-month').value,count:document.querySelector('#nz-count').textContent,first:[...document.querySelectorAll('#nz-grid .nz-card')].filter(c=>!c.hidden).slice(0,6).map(c=>c.dataset.slug).join(',')}));
  r.overflowJf=await ov();}
 await fresh();
 try{await p.locator('#tour-packages').scrollIntoViewIfNeeded();await p.waitForTimeout(600);await p.click('#tour-packages .nz-reg[data-r="himachal"]');await p.waitForTimeout(500);
  r.him=await p.evaluate(()=>document.querySelector('#nz-count').textContent);
  await p.click('#nz-bar [data-k="price"][data-v="u15"]');await p.waitForTimeout(400);
  r.u15=await p.evaluate(()=>[...document.querySelectorAll('#nz-grid .nz-card')].filter(c=>!c.hidden).map(c=>c.dataset.slug).join(','));
  await p.click('#nz-ppx button[data-n="2"]');await p.waitForTimeout(400);
  r.ppx2=await p.evaluate(()=>{const c=document.querySelector('#nz-grid [data-slug="manali-chandigarh"] .nz-price');return c&&c.innerText.replace(/\n/g,' | ')});
  await p.click('#nz-ppx button[data-n="1"]');
  await p.evaluate(()=>document.querySelector('#nz-grid [data-slug="manali-chandigarh"]').scrollIntoView({block:'center'}));await p.waitForTimeout(400);await p.screenshot({path:`${out}/${name}-cards.png`});
  r.ladakh=await (async()=>{await p.click('#tour-packages .nz-reg[data-r="ladakh"]');await p.waitForTimeout(500);return p.evaluate(()=>[...document.querySelectorAll('#tour-packages .nz-card')].filter(c=>c.offsetParent).length)})();
 }catch(e){r.explorer='ERR '+e.message.slice(0,100)}
 for(const sl of ['manali-chandigarh','romantic-shimla-manali-chandigarh','shimla-manali-honeymoon-delhi','kashmir-vaishnodevi-houseboat']){
  await fresh('#trip-'+sl);await p.waitForTimeout(1500);
  r['sheet_'+sl]=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return {open:!s.hidden&&s.getBoundingClientRect().height>200,title:(s.querySelector('h2,h3')||{}).textContent,wa:s.querySelectorAll('a[href*="wa.me"]').length,price:(s.innerText.match(/₹[\d,]+/)||[''])[0],days:(s.innerText.match(/Day \d/g)||[]).length}});
  if(sl==='manali-chandigarh'){await p.screenshot({path:`${out}/${name}-sheet.png`});
   const tabs=await p.$$('#nz-sheet [role=tab]');r.tabs=tabs.length;for(const t of tabs){const txt=(await t.textContent()).trim();if(/plan|itiner|day/i.test(txt)){await t.click();await p.waitForTimeout(500);r.itin=await p.evaluate(()=>document.querySelector('#nz-sheet').innerText.match(/Pandoh|Solang|Hadimba/g));await p.screenshot({path:`${out}/${name}-sheet-itin.png`});break}}}
 }
 await fresh();
 try{await p.click('#tpe-go',{timeout:5000});await p.waitForTimeout(1500);r.planner=await p.evaluate(()=>([...document.querySelectorAll('iframe')].map(x=>x.src).find(s=>/plan-your-trip/.test(s))||location.href).replace('https://suzutravels.com','').slice(0,60))}catch(e){r.planner='ERR '+e.message.slice(0,80)}
 await fresh();try{await p.locator('a.nz-btn[href="#hero-search"]').first().click({timeout:5000});await p.waitForTimeout(1200);r.book=await p.evaluate(()=>{const e=document.querySelector('#hero-search'),w=e&&e.closest('.hero-search-wrapper');return !!(w&&w.classList.contains('active'))||!!(e&&e.getBoundingClientRect().height>100)})}catch(e){r.book='ERR '+e.message.slice(0,60)}
 r.overflowEnd=await ov();
 r.errors=[...new Set(errs)];r.console=[...new Set(cons)].slice(0,5);r.bad=[...new Set(bad)].slice(0,6);r.posts=posts;res[name]=r;await ctx.close()}
console.log(JSON.stringify(res,null,1));await b.close()})();
