const {chromium,devices}=require('playwright');const fs=require('fs');
const SEL=['#szcta','#szcta a','#plan-trip','#plan-trip .szx-fbox','.szf','.szf .szf-b','.nz-ny-g','.nz-jf-act','.tpe-quick','.tpe-quick>*','#sz-sa','#sz-sa .sa-bub','.nz-ny-h .nz-jf-t','#tp-engine','#nz-hero'];
const P=['display','position','height','min-height','padding-top','padding-bottom','padding-left','padding-right','margin-top','flex-wrap','flex-grow','flex-basis','background-color','color','font-size','font-weight','border-radius','gap','grid-template-columns','overflow-x','white-space','justify-content','max-width'];
(async()=>{const b=await chromium.launch();const res={};
for(const f of process.argv.slice(2)){res[f]={};for(const [name,opts] of [['desktop',{viewport:{width:1440,height:900}}],['mobile',devices['Pixel 7']]]){
const ctx=await b.newContext({...opts,serviceWorkers:'block'});const h=fs.readFileSync(f,'utf8');
await ctx.route(u=>/^https:\/\/suzutravels\.com\/(\?|$)/.test(u.toString()),r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:h}));
await ctx.route(/admin-ajax/,r=>r.fulfill({status:200,body:'{}'}));
const p=await ctx.newPage();await p.goto('https://suzutravels.com/?nc=1',{waitUntil:'load'});await p.waitForTimeout(5000);
res[f][name]=await p.evaluate(([SEL,P])=>{const o={};SEL.forEach(s=>{[...document.querySelectorAll(s)].slice(0,8).forEach((e,i)=>{const c=getComputedStyle(e);o[s+'['+i+']']=P.map(k=>k+':'+c.getPropertyValue(k)).join(';')+';rect:'+Math.round(e.getBoundingClientRect().height)})});return o},[SEL,P]);await ctx.close()}}
const [a,c]=process.argv.slice(2);let diff=0,n=0;for(const v of ['desktop','mobile']){for(const k in res[a][v]){n++;if(res[a][v][k]!==res[c][v][k]){diff++;console.log('DIFF',v,k,'\n  A',res[a][v][k],'\n  B',res[c][v][k])}}for(const k in res[c][v])if(!(k in res[a][v])){diff++;console.log('NEW',v,k)}}
console.log('compared',n,'diffs',diff);await b.close()})();
