// node verify.js <after.html|LIVE> <outdir> [iso-date]
const {chromium,devices}=require('playwright');const fs=require('fs'),path=require('path');
const src=process.argv[2],out=process.argv[3],date=process.argv[4];
(async()=>{const b=await chromium.launch();const res={};
for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
 const ctx=await b.newContext({...opts,serviceWorkers:'block',acceptDownloads:true});
 if(src!=='LIVE'){const h=fs.readFileSync(src,'utf8');
  await ctx.route(u=>{const s=u.toString();return s==='https://suzutravels.com/'||/^https:\/\/suzutravels\.com\/[?#]/.test(s)},r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
  await ctx.route(/\/nz\/fonts\/(Sora|PJS)-/,r=>{const f=path.join(__dirname,'nz/fonts',new URL(r.request().url()).pathname.split('/').pop());fs.existsSync(f)?r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(f)}):r.continue()});
  await ctx.route(/\/nz\/js\//,r=>{const f=path.join(__dirname,'nz/js',new URL(r.request().url()).pathname.split('/').pop());fs.existsSync(f)?r.fulfill({status:200,contentType:'application/javascript; charset=utf-8',body:fs.readFileSync(f)}):r.continue()});}
 const posts=[];await ctx.route(/admin-ajax\.php/,r=>{if(r.request().method()==='POST')posts.push((r.request().postData()||'').slice(0,90));r.fulfill({status:200,body:'{"success":true}'})});
 await ctx.addInitScript(d=>{navigator.sendBeacon=()=>true;window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.__cls+=e.value})).observe({type:'layout-shift',buffered:true});
  if(d){const off=new Date(d).getTime()-Date.now(),O=Date;window.Date=class extends O{constructor(...a){a.length?super(...a):super(O.now()+off)}static now(){return O.now()+off}}}},date||null);
 const p=await ctx.newPage();const errs=[],cons=[],bad=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));p.on('console',m=>{if(m.type()==='error')cons.push(m.text().slice(0,140))});const gf=[];p.on('request',q=>{if(/fonts\.(googleapis|gstatic)/.test(q.url()))gf.push(q.url())});p.on('response',r=>{if(r.status()>=400&&/suzutravels/.test(r.url()))bad.push(r.status()+' '+r.url())});
 const fresh=async(h='')=>{for(let i=0;i<3;i++)try{await p.goto('https://suzutravels.com/?nc='+Date.now()+h,{waitUntil:'load',timeout:90000});break}catch(e){await p.waitForTimeout(1500)}await p.waitForTimeout(2500)};
 const r={};await fresh();
 r.cls=await p.evaluate(()=>+__cls.toFixed(4));r.h1=await p.locator('h1').count();const ov=()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);r.overflow=await ov();
 r.keep=await p.evaluate(()=>['himachal-weather','nzw-js','sbx','sbx-js','tp-engine','tp-engine-js','nz-ap-loader','nz-sa-loader','nz-webmcp-js','nz-data','nz-pass','nz-pass-js','nz-snow','nz-lw','nz-ny'].filter(i=>!document.getElementById(i)));
 r.tp=await p.evaluate(()=>{const q=document.querySelector('#tp-engine').getBoundingClientRect();return q.height>0&&q.top<innerHeight});
 r.sb=await p.evaluate(()=>document.querySelector('#nz-sb').innerText.slice(0,120).replace(/\n/g,' | '));r.ny=await p.evaluate(()=>!document.querySelector('#nz-ny').hidden);
 r.fonts=await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style).filter(x=>/Sora|Jakarta/.test(x)&&!/Fb/.test(x)));
 r.h1font=await p.evaluate(()=>{const h=document.querySelector('h1');return getComputedStyle(h).fontFamily.slice(0,40)+' | ok='+document.fonts.check('700 20px Sora')+'/'+document.fonts.check('400 16px "Plus Jakarta Sans"')});
 r.gfReq=gf.length;
 r.explore=await p.evaluate(()=>{const x=document.querySelector('#nz-explore');return {links:x.querySelectorAll('a').length,folds:x.querySelectorAll('details').length,new:['adventure/things-to-do-in-palampur/','tours/winter-spiti-expedition/','manali-kab-jaye/','cellular-jail/'].map(u=>!!x.querySelector('a[href="https://suzutravels.com/'+u+'"]'))}});
 await p.evaluate(()=>{const d=[...document.querySelectorAll('#nz-explore details')].find(d=>/More Himachal plans/.test(d.querySelector('summary').textContent));d.open=true;d.scrollIntoView()});await p.waitForTimeout(600);await p.screenshot({path:`${out}/${name}-explore.png`});

 await p.evaluate(()=>document.querySelector('#nz-pass').scrollIntoView({block:'start'}));await p.waitForTimeout(900);
 r.pass=await p.evaluate(()=>{const x=document.querySelector('#nz-pass');const it=[...x.querySelectorAll('.nz-pass-i')];return {m:x.querySelector('#nz-pass-m').textContent,sum:x.querySelector('#nz-pass-sum').textContent,st:it.map(i=>i.querySelector('b').textContent+'='+i.getAttribute('data-s')).join(', '),tips:[...x.querySelectorAll('#nz-pass-tip p')].filter(p=>!p.hidden).map(p=>p.getAttribute('data-when')),links:x.querySelectorAll('a').length,minTap:Math.min(...[...x.querySelectorAll('a.nz-pass-a,.nz-pass-mo button')].map(e=>e.getBoundingClientRect().height))}});
 await p.screenshot({path:`${out}/${name}-pass.png`});
 for(let k=0;k<6;k++)await p.click('#nz-pass .nz-pass-mo button[data-d="1"]');await p.waitForTimeout(300);
 r.pass6=await p.evaluate(()=>{const x=document.querySelector('#nz-pass');return [x.querySelector('#nz-pass-m').textContent,x.querySelector('#nz-pass-sum').textContent,[...x.querySelectorAll('#nz-pass-tip p')].filter(p=>!p.hidden).map(p=>p.getAttribute('data-when')).join('+')]});
 await p.screenshot({path:`${out}/${name}-pass-june.png`});
 r.overflowPass=await ov();
 r.overflow2=await ov();await fresh();
 try{await p.click('#tpe-go',{timeout:5000});await p.waitForTimeout(1500);r.planner=await p.evaluate(()=>([...document.querySelectorAll('iframe')].map(x=>x.src).find(s=>/plan-your-trip/.test(s))||location.href).replace('https://suzutravels.com','').slice(0,60))}catch(e){r.planner='ERR '+e.message.slice(0,80)}
 await fresh();try{await p.locator('a.nz-btn[href="#hero-search"]').first().click({timeout:5000});await p.waitForTimeout(1200);r.book=await p.evaluate(()=>{const e=document.querySelector('#hero-search'),w=e&&e.closest('.hero-search-wrapper');return !!(w&&w.classList.contains('active'))||!!(e&&e.getBoundingClientRect().height>100)})}catch(e){r.book='ERR'}
 await fresh();try{await p.locator('#tour-packages').scrollIntoViewIfNeeded();await p.waitForTimeout(800);await p.click('#tour-packages .nz-reg[data-r="ladakh"]');await p.waitForTimeout(600);r.ladakh=await p.evaluate(()=>[...document.querySelectorAll('#tour-packages .nz-card')].filter(c=>c.offsetParent).length);
  await p.locator('#tour-packages .nz-card:visible').first().locator('[data-open]').first().click();await p.waitForTimeout(1200);r.sheet=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return [s.getBoundingClientRect().height>200,s.querySelectorAll('a[href*="wa.me"]').length,location.hash]})}catch(e){r.sheet='ERR '+e.message.slice(0,90)}
 await fresh('#trip-mussoorie');r.deep=await p.evaluate(()=>{const s=document.querySelector('#nz-sheet');return !s.hidden&&/Mussoorie/.test(s.innerText)});
 r.errors=[...new Set(errs)];r.console=[...new Set(cons)].slice(0,5);r.bad=[...new Set(bad)].slice(0,6);r.posts=posts;res[name]=r;await ctx.close()}
console.log(JSON.stringify(res,null,1));await b.close()})();
