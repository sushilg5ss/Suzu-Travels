/* SUZU NATURE 2026-10 — hero slider, trip explorer, trip sheet, guest stories */
(function(){
"use strict";
var D=JSON.parse(document.getElementById('nz-data').textContent);
var NZX=null,NZXP=null;function nzLoadX(){if(NZX)return Promise.resolve(NZX);if(NZXP)return NZXP;NZXP=fetch('/suzu-nz-trips.json?v=3',{credentials:'omit'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){D.trips.forEach(function(t){var x=j[t.slug];if(x)for(var k in x)t[k]=x[k]});NZX=j;return j}).catch(function(e){NZXP=null;throw e});return NZXP}
window.addEventListener('load',function(){setTimeout(function(){nzLoadX().catch(function(){})},2500)});var _tp=document.getElementById('tour-packages');if(_tp){['pointerover','touchstart','focusin'].forEach(function(ev){_tp.addEventListener(ev,function(){nzLoadX().catch(function(){})},{once:true,passive:true})})}
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var SVG=D.svg, WA='919816746566';
var inr=function(n){return '₹'+Math.round(n).toLocaleString('en-IN')};
document.documentElement.classList.add('nz-js');

/* ================= HERO (film-synced) ================= */
(function hero(){
  var H=$('#nz-hero'); if(!H||!$('.nz-film',H))return; /* film replaced by #tp-engine (15 Oct 2026) */
  var V=$('.nz-film',H), S=D.slides, dots=$$('.nz-dot',H), cal=$('.nz-cal',H), cap=$('.nz-cap',H), go=$('#nz-go');
  var SC=D.film.scene, TR=D.film.tr, N=S.length, cur=-1, paused=false;
  var portrait=window.matchMedia('(max-aspect-ratio: 4/5)');
  var lite=V.getAttribute('data-lite')==='1',seekTo=null,userPlay=false;
  function pick(){var f=portrait.matches?D.film.p:D.film.l;var want=f.src;if(lite){V.poster=f.poster;V.setAttribute('data-cur',want);return}if(V.getAttribute('data-cur')===want&&V.querySelector('source'))return;var t=seekTo!=null?seekTo:(V.currentTime||0);seekTo=null;
    V.setAttribute('data-cur',want);V.poster=f.poster;V.innerHTML='<source src="'+f.src+'" type="video/mp4"><source src="'+f.webm+'" type="video/webm">';V.load();
    V.addEventListener('loadedmetadata',function once(){V.removeEventListener('loadedmetadata',once);try{V.currentTime=t}catch(e){}if(!paused&&(!reduce||userPlay)){var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}});}
  function unlock(){lite=false;userPlay=true;V.removeAttribute('data-lite');V.preload='auto';V.removeAttribute('data-cur');pick()}
  if(lite)pick(); if(portrait.addEventListener)portrait.addEventListener('change',pick);
  function title(i){
    var s=S[i],g=D.cal[s.key];if(!g)return;
    cal.setAttribute('viewBox','-20 -20 '+(g.w+40)+' '+(g.h+40));
    cal.innerHTML='<defs><linearGradient id="nzGold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF2C2"/><stop offset=".45" stop-color="#F7C948"/><stop offset="1" stop-color="#D99A12"/></linearGradient><linearGradient id="nzShine" x1="0" x2="1"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset=".65" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'+
      g.d.map(function(d){return '<path pathLength="1" d="'+d+'"/>'}).join('')+'<g class="shine">'+g.d.map(function(d){return '<path d="'+d+'" style="fill:url(#nzShine);stroke:none;fill-opacity:1;animation:none"/>'}).join('')+'</g>';
    cal.setAttribute('aria-label',s.name);
    cal.classList.remove('draw');void cal.getBoundingClientRect();cal.classList.add('draw');
    cap.classList.remove('in');void cap.offsetWidth;cap.classList.add('in');
    cap.innerHTML='<b>'+s.name+'</b><span>'+s.line+'</span>'+(s.chip?'<span class="chip">'+s.chip+'</span>':'');
    go.href=s.url;go.querySelector('span').textContent='Explore '+s.name;
    dots.forEach(function(d,k){d.setAttribute('aria-current',k===i?'true':'false')});
  }
  function sceneAt(t){var x=(t+TR*.5)/SC;return Math.floor(x)%N}
  function tick(){
    if(V.paused&&!lite){rafOn=false;return}
    var t=V.currentTime||0, i=sceneAt(t);
    if(i!==cur){cur=i;title(i);if(!reduce&&document.activeElement&&document.activeElement.classList&&document.activeElement.classList.contains('nz-dot')){}else{var dd=dots[i];var rail=dd&&dd.parentNode;if(rail&&rail.scrollWidth>rail.clientWidth)rail.scrollTo({left:dd.offsetLeft-rail.clientWidth/2+dd.clientWidth/2,behavior:reduce?'auto':'smooth'})}}
    var local=((t-i*SC)%(N*SC)+N*SC)%(N*SC);if(i===0&&t>SC*N-TR)local=0;
    var b=dots[i]&&dots[i].querySelector('.bar');if(b)b.style.width=Math.max(0,Math.min(100,local/SC*100))+'%';
    dots.forEach(function(d,k){if(k!==i){var bb=d.querySelector('.bar');if(bb)bb.style.width='0%'}});
    if(rafOn)requestAnimationFrame(tick);
  }
  var rafOn=true,heroIn=true;function rafGo(){if(!rafOn&&heroIn&&!document.hidden){rafOn=true;requestAnimationFrame(tick)}}
  V.addEventListener('timeupdate',rafGo);V.addEventListener('play',rafGo);
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){heroIn=es[0].isIntersecting;if(!heroIn)rafOn=false;else rafGo()}).observe(H);
  document.addEventListener('visibilitychange',function(){if(document.hidden)rafOn=false;else rafGo()});
  title(0);cur=0;requestAnimationFrame(tick);
  dots.forEach(function(d,k){d.addEventListener('click',function(){if(lite){seekTo=k*SC+.02;cur=-1;setPause(false);return}try{V.currentTime=k*SC+.02}catch(e){}cur=-1;if(!paused){var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}})});
  var pb=$('.nz-pause',H);
  function setPause(p){paused=p;pb.setAttribute('aria-label',p?'Play film':'Pause film');pb.innerHTML=p?SVG.play:SVG.pause;if(p)V.pause();else{if(lite){unlock();return}var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}}
  pb.addEventListener('click',function(){setPause(!paused)});
  if(lite){paused=true;pb.innerHTML=SVG.play;pb.setAttribute('aria-label','Play film')}
  if(reduce){paused=true;pb.innerHTML=SVG.play;V.removeAttribute('autoplay');try{V.pause()}catch(e){}}
  document.addEventListener('visibilitychange',function(){if(document.hidden)V.pause();else if(!paused){var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){if(paused)return;if(es[0].isIntersecting){var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}else V.pause()}).observe(H);
  /* mouse depth tilt: film drifts one way, text the other */
  var fw=$('.nz-film-wrap',H),tl=$('.nz-tilt',H);
  if(!reduce&&window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    H.addEventListener('mousemove',function(e){var r=H.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
      fw.style.transform='translate3d('+(-x*18)+'px,'+(-y*12)+'px,0) scale(1.02)';tl.style.transform='translate3d('+(x*10)+'px,'+(y*6)+'px,0)'});
    H.addEventListener('mouseleave',function(){fw.style.transform='';tl.style.transform=''});
  }
  /* India film lightbox (the approved HyperFrames film) */
  var fb=$('#nz-filmbtn');
  if(fb)fb.addEventListener('click',function(){
    var lb=document.createElement('div');lb.className='nz nz-lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-label','Suzu India film');
    lb.innerHTML='<video controls autoplay playsinline poster="'+D.film.india.poster+'"><source src="'+D.film.india.webm+'" type="video/webm"><source src="'+D.film.india.mp4+'" type="video/mp4"></video><button type="button" aria-label="Close">'+SVG.x+'</button>';
    document.body.appendChild(lb);V.pause();
    function close(){lb.remove();document.removeEventListener('keydown',esc);if(!paused){var pr=V.play();if(pr&&pr.catch)pr.catch(function(){})}fb.focus()}
    function esc(e){if(e.key==='Escape')close()}
    lb.querySelector('button').onclick=close;lb.addEventListener('click',function(e){if(e.target===lb)close()});document.addEventListener('keydown',esc);lb.querySelector('button').focus();
  });
  /* ridge parallax */
  var r1=$('.nz-ridges .r1',H),r2=$('.nz-ridges .r2',H);
  if(!reduce&&r1&&r2)window.addEventListener('scroll',function(){var y=Math.min(window.scrollY,900);r1.style.transform='translateY('+(y*.06)+'px)';r2.style.transform='translateY('+(y*.12)+'px)'},{passive:true});
})();

function nzRest(){
/* ================= REVEAL ================= */
(function(){
  if(reduce||!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px',threshold:.06});
  $$('.nz-xp,.nz-vid,.nz-head').forEach(function(el,k){el.classList.add('nz-rv');el.style.transitionDelay=((k%4)*70)+'ms';io.observe(el)});
})();

/* ================= TRIP EXPLORER ================= */
var T=D.trips,BY={};T.forEach(function(t){BY[t.slug]=t});
var saved=[];try{saved=JSON.parse(localStorage.getItem('suzu-saved')||'[]')||[]}catch(e){saved=[]}
function persist(){try{localStorage.setItem('suzu-saved',JSON.stringify(saved))}catch(e){}}
var tt;function toast(m){var el=$('#nz-toast');el.textContent=m;el.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){el.classList.remove('on')},1900)}
function paintSaved(){$$('.nz-save').forEach(function(b){b.setAttribute('aria-pressed',saved.indexOf(b.dataset.slug)>-1?'true':'false')});var n=$('#nz-saved-n');if(n)n.textContent=saved.length}
function toggleSave(slug){var k=saved.indexOf(slug);if(k>-1){saved.splice(k,1);toast('Removed from saved trips')}else{saved.push(slug);toast('Saved. Tap “Saved” to see it again.')}persist();paintSaved();if(st.saved)apply()}

var st={region:'all',theme:'',dur:'',price:'',month:'',saved:false,sort:'rec',all:false};
var LIMIT=(window.innerWidth<700?6:12); /* 2026-11-06: 6 cards on phones, "Show all" for the rest */
function match(t){
  if(st.region!=='all'&&t.region!==st.region)return false;
  if(st.theme&&t.themes.indexOf(st.theme)<0)return false;
  if(st.dur){var d=t.days<=4?'s':t.days<=7?'m':'l';if(d!==st.dur)return false}
  if(st.price==='shown'&&!t.price)return false;
  if(st.price==='u15'&&!(t.price&&t.price<15000))return false;
  if(st.price==='u25'&&!(t.price&&t.price<=25000))return false;
  if(st.month&&t.months.indexOf(+st.month)<0)return false;
  if(st.saved&&saved.indexOf(t.slug)<0)return false;
  return true;
}
/* 2026-11-26: "Coldest nights" order (automatic when the Snow chip is on + Recommended) from the shared MET Norway feed, and a "Best value" ₹-per-day line. */
var COLD=null,coldBusy=false,PD=false;
function coldV(t){var c=COLD&&COLD.m[t.slug];return c?c[0]:999}
function loadCold(){
  if(COLD||coldBusy)return;var cn=navigator.connection;
  if((cn&&cn.saveData)||!window.nzWxFeed||typeof wxPlaces!=='function'){COLD={m:{},n:0};return}
  coldBusy=true;
  window.nzWxFeed().then(function(d){
    var m={},n=0,up=Date.parse(d&&d.updated);
    if(up&&Date.now()-up<=36e5*30){
      var B={};(d.places||[]).concat(d.more||[]).forEach(function(p){if(p&&p.id)B[p.id]=p});
      var today;try{today=new Date().toLocaleDateString('en-CA',{timeZone:'Asia/Kolkata'})}catch(_){today=new Date().toISOString().slice(0,10)}
      var f=false;try{f=localStorage.getItem('nzw-unit')==='f'}catch(_){}
      T.forEach(function(t){var best=null;
        wxPlaces(t).forEach(function(v){var p=B[v[1]];if(!p||!p.days)return;
          var x=p.days.filter(function(y){return y&&y.d===today})[0];if(!x||typeof x.lo!=='number')return;
          var sn=p.days.some(function(y){return y&&y.snow&&y.d>=today}),sc=x.lo-(sn?100:0);
          if(!best||sc<best[0])best=[sc,v[0],x.lo,sn]});
        if(best){m[t.slug]=best;n++}});
      $$('#nz-grid .nz-card[data-slug]').forEach(function(c){var o=m[c.dataset.slug],fx=c.querySelector('.nz-facts');if(!o||!fx||c.querySelector('.nz-cold'))return;
        var v=f?Math.round(o[2]*9/5+32):Math.round(o[2]),sp=document.createElement('span');sp.className='nz-fact nz-cold';
        sp.textContent=o[3]?'❄ Snow forecast · '+o[1]:'Night low '+String(v).replace('-','−')+'° · '+o[1];
        sp.title='MET Norway forecast, tonight';fx.insertBefore(sp,fx.firstChild)});
    }
    COLD={m:m,n:n};coldBusy=false;apply();
  }).catch(function(){COLD={m:{},n:0};coldBusy=false;apply()});
}
function paintPd(){if(PD)return;PD=true;
  $$('#nz-grid .nz-card[data-slug]').forEach(function(c){var t=BY[c.dataset.slug],w=c.querySelector('.nz-price>div:first-child');if(!t||!t.price||!t.days||!w)return;
    var sp=document.createElement('span');sp.className='nz-pdv';sp.textContent='≈ ₹'+Math.round(t.price/t.days).toLocaleString('en-IN')+' a day per person';w.appendChild(sp)})}
function apply(){
  var grid=$('#nz-grid');if(!grid)return;
  var order=T.slice();
  var pv=function(t){return t.price||1e9};
  if(st.sort==='lo')order.sort(function(a,b){return pv(a)-pv(b)});
  if(st.sort==='short')order.sort(function(a,b){return a.days-b.days});
  if(st.sort==='long')order.sort(function(a,b){return b.days-a.days});
  if(st.sort==='pd'){order.sort(function(a,b){return (a.price?a.price/a.days:1e9)-(b.price?b.price/b.days:1e9)});paintPd()}
  var coldOn=st.sort==='cold'||(st.sort==='rec'&&st.theme==='snow');
  if(coldOn&&!COLD)loadCold();
  var coldLive=!!(coldOn&&COLD&&COLD.n);
  if(coldLive)order.sort(function(a,b){return coldV(a)-coldV(b)});
  grid.classList.toggle('nz-cold-on',coldLive);grid.classList.toggle('nz-pd-on',st.sort==='pd');
  var shown=0,match_n=0;
  order.forEach(function(t){var c=grid.querySelector('[data-slug="'+t.slug+'"]');if(!c)return;grid.appendChild(c);var ok=match(t);if(ok)match_n++;var vis=ok&&(st.all||match_n<=LIMIT);c.hidden=!vis;if(vis)shown++});
  $('#nz-empty').hidden=match_n>0;
  var more=$('#nz-more');more.hidden=st.all||match_n<=LIMIT;more.querySelector('span').textContent='Show all '+match_n+' trips';
  var any=st.theme||st.dur||st.price||st.month||st.region!=='all'||st.saved;
  $('#nz-clear').hidden=!any;
  var rn=(D.regions.filter(function(r){return r[0]===st.region})[0]||['','All India'])[1];
  var txt=(match_n===T.length?'All '+T.length+' trips across India':match_n+' trip'+(match_n===1?'':'s')+(st.region!=='all'?' in '+rn:''));
  if(st.month)txt+=' that run in '+D.months[+st.month-1];
  if(st.saved)txt+=' · saved';
  if(coldLive)txt+=' · coldest nights first (live forecast)';
  if(st.sort==='pd')txt+=' · lowest ₹ per day first';
  $('#nz-count').textContent=txt;
  $$('.nz-reg').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.r===st.region?'true':'false')});
  $$('#nz-bar [data-k]').forEach(function(b){var k=b.dataset.k;b.setAttribute('aria-pressed',(k==='saved'?st.saved:st[k]===b.dataset.v)?'true':'false')});
}
function clearAll(){st.region='all';st.theme='';st.dur='';st.price='';st.month='';st.saved=false;st.all=false;var m=$('#nz-month');if(m)m.value='';apply()}
if($('#nz-grid')){
  $$('.nz-reg').forEach(function(b){b.addEventListener('click',function(){st.region=b.dataset.r;st.all=false;apply()})});
  $('#nz-bar').addEventListener('click',function(e){var b=e.target.closest('[data-k]');if(!b)return;var k=b.dataset.k;if(k==='saved')st.saved=!st.saved;else st[k]=st[k]===b.dataset.v?'':b.dataset.v;st.all=false;apply()});
  $('#nz-month').addEventListener('change',function(){st.month=this.value;apply()});
  $('#nz-sort').addEventListener('change',function(){st.sort=this.value;apply()});
  $('#nz-clear').addEventListener('click',clearAll);$('#nz-clear2').addEventListener('click',clearAll);
  $('#nz-more').addEventListener('click',function(){st.all=true;apply()});
  $('#nz-grid').addEventListener('click',function(e){var s=e.target.closest('.nz-save');if(s){e.preventDefault();toggleSave(s.dataset.slug);return}
    var o=e.target.closest('[data-open]');if(o){e.preventDefault();openTrip(o.dataset.open)}});
  $$('[data-nz-region]').forEach(function(a){a.addEventListener('click',function(e){var r=a.getAttribute('data-nz-region');if(!$('.nz-reg[data-r="'+r+'"]'))return;e.preventDefault();st.region=r;st.all=false;apply();$('#tour-packages').scrollIntoView({behavior:reduce?'auto':'smooth'})})});
  paintSaved();apply();
}

/* ================= TRIP SHEET ================= */
var TIERS=[["Deluxe",1,"Good 3★ hotels"],["Super Deluxe",1.18,"4★ hotels"],["Luxury",1.35,"5★ hotels & resorts"]],PEAK=1.25;
var cur=null,lastFocus=null,sel={tier:0,peak:false,date:'',adults:2,kids:0,name:'',phone:''};
function isPeak(ds){if(!ds)return null;var d=new Date(ds+'T00:00:00'),m=d.getMonth()+1,day=d.getDate();return (m===3&&day>=15)||m===4||m===5||m===6||m===10||(m===12&&day>=20)||(m===1&&day<=5)}
function ymd(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function season(ds){var d=ds?new Date(ds+'T00:00:00'):new Date();var pk=!!isPeak(ymd(d)),n=new Date(d);for(var i=0;i<200;i++){n.setDate(n.getDate()+1);if(!!isPeak(ymd(n))!==pk)break}
  return {peak:pk,next:n.getDate()+' '+D.months[n.getMonth()].slice(0,3),label:d.getDate()+' '+D.months[d.getMonth()].slice(0,3)}}
var SHARE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>';
function tripUrl(t){return location.origin+location.pathname+'#trip-'+t.slug}
function shareTrip(t){var u=tripUrl(t),txt=t.title+' ('+t.days+'D/'+t.nights+'N) by Suzu Travels';
  if(navigator.share){navigator.share({title:t.title,text:txt,url:u}).catch(function(){});return}
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(function(){toast('Trip link copied')},function(){window.open('https://wa.me/?text='+encodeURIComponent(txt+' '+u),'_blank','noopener')});return}
  window.open('https://wa.me/?text='+encodeURIComponent(txt+' '+u),'_blank','noopener')}
function setHash(slug){try{history.replaceState(history.state,'',slug?'#trip-'+slug:location.pathname+location.search)}catch(e){}}
function pp(t){if(!t.price)return 0;return Math.round(t.price*(t.tiers?TIERS[sel.tier][1]:1)*(sel.peak?PEAK:1))}
function waLink(text){return 'https://wa.me/'+WA+'?text='+encodeURIComponent(text)}
function srcTag(){try{return localStorage.getItem('szl_src')||'DR'}catch(e){return 'DR'}}
function phoneOk(p){var d=(p||'').replace(/\D/g,'');if(d.length===12&&d.indexOf('91')===0)d=d.slice(2);return /^[6-9]\d{9}$/.test(d)}
/* On the live site every booking request is also saved in WordPress (same handler as the homepage planner) and counted as a Google Ads lead. */
function postLead(f){
  if(!D.live)return null;var ref='SZ-'+String(Date.now()).slice(-6);
  try{var fd=new FormData();fd.append('action','suzu_submit_landing_form');fd.append('name',f.name);fd.append('contact',f.phone);fd.append('email','');
    fd.append('destination',f.dest+'  •  Source: '+srcTag()+'  •  Ref: '+ref);fd.append('travel_date',f.date||'');fd.append('message',f.msg+'\nSource: '+srcTag()+' | Page: '+location.pathname+' | Ref: '+ref);
    if(!(navigator.sendBeacon&&navigator.sendBeacon('/wp-admin/admin-ajax.php',fd)))fetch('/wp-admin/admin-ajax.php',{method:'POST',body:fd,keepalive:true}).catch(function(){});
    if(typeof gtag==='function')gtag('event','conversion',{'send_to':'AW-17212172485/SPBwCPbf_9saEMXRs49A'});}catch(e){}
  return ref;
}
function openTrip(slug){var t=BY[slug];if(!t)return;if(!NZX){nzLoadX().then(function(){openTrip(slug)},function(){location.href=t.url});return}cur=t;sel.tier=0;sel.peak=season(sel.date||'').peak;setHash(slug);lastFocus=document.activeElement;renderTrip();
  var sh=$('#nz-sheet'),sc=$('#nz-scrim');sh.hidden=false;sc.hidden=false;requestAnimationFrame(function(){sh.classList.add('on');sc.classList.add('on')});
  document.documentElement.style.overflow='hidden';document.documentElement.classList.add('nz-open');setTimeout(function(){var c=$('.nz-close',sh);if(c)c.focus()},60)}
function closeTrip(){if(/^#trip[-=]/.test(location.hash))setHash('');var sh=$('#nz-sheet'),sc=$('#nz-scrim');sh.classList.remove('on');sc.classList.remove('on');document.documentElement.style.overflow='';document.documentElement.classList.remove('nz-open');setTimeout(function(){sh.hidden=true;sc.hidden=true},320);if(lastFocus)lastFocus.focus()}
$('#nz-scrim').addEventListener('click',closeTrip);
document.addEventListener('keydown',function(e){var sh=$('#nz-sheet');if(sh.hidden)return;if(e.key==='Escape')closeTrip();
  if(e.key==='Tab'){var f=$$('button,a,input,select,summary',sh).filter(function(x){return x.offsetParent!==null});if(!f.length)return;var a=f[0],z=f[f.length-1];
  if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
function msMin(){var d=new Date();d.setDate(d.getDate()+3);return ymd(d)}
function monthStrip(t){try{var gm=t.months||[],now=new Date(),y=now.getFullYear(),m0=now.getMonth(),li='',good=0,mn=msMin(),sm=(sel.date||'').slice(0,7);
  for(var k=0;k<12;k++){var m=(m0+k)%12,yy=y+Math.floor((m0+k)/12),dim=new Date(yy,m+1,0).getDate(),pk=0,ym=yy+'-'+('0'+(m+1)).slice(-2);
    for(var d=1;d<=dim;d++){if(isPeak(ym+'-'+('0'+d).slice(-2)))pk++}
    var g=gm.indexOf(m+1)>-1;if(g)good++;var nm=D.months[m],pc=pk===dim?' p':(pk?' pp':''),ds=ym+'-01';if(ds<mn)ds=mn;
    li+='<li class="'+(g?'g':'')+pc+(k===0?' now':'')+'"><button type="button" data-ms="'+ds+'" aria-pressed="'+(sm===ym)+'" aria-label="'+nm+' '+yy+': '+(g?'good time to go':'not the usual season')+(pk===dim?', peak rates':pk?', peak rates on some dates':'')+(k===0?' (this month)':'')+'. Show prices for this month"><b>'+nm.slice(0,3)+'</b><small>&#8217;'+String(yy).slice(-2)+'</small></button></li>'}
  if(!gm.length)return '';
  return '<div class="nz-ms"><p class="nz-ms-h"><b>When to go</b><span><i></i>Good months<i class="p"></i>Peak-rate dates</span></p><ol>'+li+'</ol>'+
  '<p class="nz-ms-n">'+(good===12?'Runs all year. Off-peak months cost less. ':'')+'Tap a month to see its rate.</p></div>'}catch(e){return ''}}
document.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('.nz-ms button[data-ms]');if(!b||!cur)return;
  try{var ds=b.getAttribute('data-ms');sel.date=ds;sel.peak=!!isPeak(ds);
  $$('.nz-ms button[data-ms]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
  var tb=$('.nz-tab[data-tab="price"]');if(tb){tb.click();try{tb.scrollIntoView({block:'nearest'})}catch(_){}}
  foot()}catch(_){}});
/* 2026-11-21: live weather on this trip's route (feed /suzu-weather-feed.json = MET Norway, same as the weather widget; fetched only when a sheet opens) */
var WXR={"manali":["Manali","manali","weather/manali/","manali-ka-mausam/"],"shimla":["Shimla","shimla","weather/shimla/","shimla-ka-mausam/"],"kufri":["Kufri","kufri","weather/kufri/","kufri-ka-mausam/"],"narkanda":["Narkanda","narkanda","weather/narkanda/","narkanda-ka-mausam/"],"solang":["Solang","solang","solang-valley-weather/",""],"solang valley":["Solang","solang","solang-valley-weather/",""],"kullu":["Kullu","kullu","kullu-weather/","kullu-ka-mausam/"],"manikaran":["Manikaran","manikaran","parvati-valley-weather/",""],"kaza":["Kaza","kaza","weather/kaza/","spiti-ka-mausam/"],"langza":["Kaza","kaza","weather/kaza/","spiti-ka-mausam/"],"kibber":["Kaza","kaza","weather/kaza/","spiti-ka-mausam/"],"hikkim":["Kaza","kaza","weather/kaza/","spiti-ka-mausam/"],"tabo":["Kaza","kaza","weather/kaza/","spiti-ka-mausam/"],"kalpa":["Kalpa","kalpa","kinnaur-weather/","kinnaur-ka-mausam/"],"sangla":["Sangla","sangla","sangla-weather/",""],"chitkul":["Chitkul","chitkul","sangla-weather/",""],"dharamshala":["Dharamshala","dharamshala","weather/dharamshala/","dharamshala-ka-mausam/"],"mcleodganj":["McLeodganj","mcleodganj","weather/dharamshala/","dharamshala-ka-mausam/"],"dalhousie":["Dalhousie","dalhousie","weather/dalhousie/","dalhousie-ka-mausam/"],"khajjiar":["Khajjiar","khajjiar","chamba-weather/","chamba-ka-mausam/"],"brajeshwari":["Kangra","kangra","kangra-weather/","kangra-ka-mausam/"],"jwala ji":["Kangra","kangra","kangra-weather/","kangra-ka-mausam/"],"chamunda":["Kangra","kangra","kangra-weather/","kangra-ka-mausam/"],"chintpurni":["Una · Chintpurni","una","una-weather/","una-ka-mausam/"],"naina devi":["Bilaspur · Naina Devi","bilaspur","bilaspur-weather/","bilaspur-ka-mausam/"],"srinagar":["Srinagar","srinagar","weather/srinagar/","srinagar-ka-mausam/"],"gulmarg":["Gulmarg","gulmarg","weather/gulmarg/","gulmarg-ka-mausam/"],"pahalgam":["Pahalgam","pahalgam","weather/pahalgam/","pahalgam-ka-mausam/"],"sonamarg":["Sonamarg","sonamarg","weather/sonmarg/","sonamarg-ka-mausam/"],"jammu":["Jammu","jammu","jammu-weather/","jammu-ka-mausam/"],"katra":["Katra","katra","vaishno-devi-weather/",""],"leh":["Leh","leh","weather/leh/","ladakh-ka-mausam/"],"nubra valley":["Nubra","nubra","nubra-valley-weather/",""],"turtuk village":["Nubra","nubra","nubra-valley-weather/",""],"pangong lake":["Pangong","pangong","pangong-weather/",""],"pangong tso":["Pangong","pangong","pangong-weather/",""],"kargil":["Kargil","kargil","kargil-weather/",""],"mussoorie":["Mussoorie","mussoorie","mussoorie-weather/","mussoorie-ka-mausam/"],"landour":["Mussoorie","mussoorie","mussoorie-weather/","mussoorie-ka-mausam/"],"dhanaulti":["Dhanaulti","dhanaulti","dhanaulti-weather/",""],"dehradun":["Dehradun","dehradun","dehradun-weather/","dehradun-ka-mausam/"],"rishikesh":["Rishikesh","rishikesh","rishikesh-weather/","rishikesh-ka-mausam/"],"shivpuri":["Rishikesh","rishikesh","rishikesh-weather/","rishikesh-ka-mausam/"],"haridwar":["Haridwar","haridwar","haridwar-weather/","haridwar-ka-mausam/"],"nainital":["Nainital","nainital","nainital-weather/","nainital-ka-mausam/"],"bhimtal":["Bhimtal","bhimtal","bhimtal-weather/",""],"jim corbett":["Corbett · Ramnagar","ramnagar","jim-corbett-weather/","ramnagar-ka-mausam/"],"ramnagar":["Corbett · Ramnagar","ramnagar","jim-corbett-weather/","ramnagar-ka-mausam/"],"kedarnath":["Kedarnath","kedarnath","kedarnath-weather/","kedarnath-ka-mausam/"],"badrinath":["Badrinath","badrinath","badrinath-weather/","badrinath-ka-mausam/"],"gangotri":["Gangotri","gangotri","gangotri-weather/",""],"yamunotri":["Yamunotri","yamunotri","yamunotri-weather/",""],"uttarkashi":["Uttarkashi","uttarkashi","uttarkashi-weather/","uttarkashi-ka-mausam/"]},WXF=null,WXB=null;
function wxPlaces(t){var out=[],seen={};(t.route||[]).concat(t.top?[t.top[0]]:[]).forEach(function(n){var v=WXR[String(n).toLowerCase().trim()];if(v&&!seen[v[2]]&&out.length<5){seen[v[2]]=1;out.push(v)}});return out}
function wxRow(t){try{var ps=wxPlaces(t);if(!ps.length)return '';var W='https://suzutravels.com/';
  return '<div class="nz-wxr"><p class="nz-wxr-h"><b>Weather on this route</b><span class="nz-wxr-u"></span></p><ul>'+ps.map(function(v){
    return '<li data-wx="'+v[1]+'"><a class="nz-wxr-a" href="'+W+v[2]+'"><span>'+v[0]+'</span><em></em></a>'+(v[3]?'<a class="nz-wxr-hi" href="'+W+v[3]+'" lang="hi" aria-label="'+v[0]+' weather in Hindi">हिंदी</a>':'')+'</li>'}).join('')+'</ul></div>'}catch(e){return ''}}
function wxPaint(d){var box=$('#nz-sc .nz-wxr');if(!box||!d)return;var up=Date.parse(d.updated);if(!up||Date.now()-up>36e5*30)return;
  if(!WXB){WXB={};(d.places||[]).concat(d.more||[]).forEach(function(p){if(p&&p.id)WXB[p.id]=p})}
  var f=false;try{f=localStorage.getItem('nzw-unit')==='f'}catch(_){}
  $$('li[data-wx]',box).forEach(function(li){var p=WXB[li.getAttribute('data-wx')];if(!p||!p.now||typeof p.now.t!=='number')return;
    var c=p.now.t,tx=f?Math.round(c*9/5+32)+'°F':Math.round(c)+'°C',sn=(p.days||[]).some(function(x){return x&&x.snow});
    li.querySelector('em').textContent=tx+(sn?' · ❄ snow':'');
    li.querySelector('.nz-wxr-a').setAttribute('aria-label',li.querySelector('span').textContent+': '+tx+' now'+(sn?', snow in the 5-day forecast':'')+'. Full forecast')});
  var u=$('.nz-wxr-u',box);if(u)try{u.textContent='Now · updated '+new Date(up).toLocaleTimeString('en-IN',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:'Asia/Kolkata'})+' IST · MET Norway'}catch(_){}}
function wxFill(){try{if(!$('#nz-sc .nz-wxr'))return;var c=navigator.connection;if(c&&c.saveData)return;
  if(!WXF)WXF=window.nzWxFeed();
  WXF.then(wxPaint).catch(function(){WXF=null})}catch(e){}}
function head(t){
  return '<div class="nz-sh-hero"><img src="'+t.img+'" alt="'+t.alt+'"><button class="nz-close" type="button" aria-label="Close">'+SVG.x+'</button>'+
  '<button class="nz-share" type="button" aria-label="Share this trip">'+SHARE+'</button>'+
  '<button class="nz-save" type="button" data-slug="'+t.slug+'" aria-pressed="'+(saved.indexOf(t.slug)>-1)+'" aria-label="Save trip" style="right:60px;top:12px">'+SVG.heart+'</button></div>'+
  '<div class="nz-sh-head"><span class="nz-eyebrow">'+t.regionName+' · from '+t.start+'</span><h2 id="nz-sh-title">'+t.title+'</h2><p style="color:var(--nz-muted)">'+t.blurb+'</p>'+
  (t.route.length?'<p class="nz-route">'+t.route.join('<i>→</i>')+'</p>':'')+'</div>'+
  '<div class="nz-qf"><div><span>Duration</span><b>'+t.days+' days · '+t.nights+' nights</b></div><div><span>Starts</span><b>'+t.start+'</b></div><div><span>'+(t.top?'Highest point':'Trip type')+'</span><b>'+(t.top?t.top[0]+' · '+t.top[1].toLocaleString('en-IN')+' m':t.typeName)+'</b></div><div><span>Best season</span><b>'+t.season+'</b></div></div>'+monthStrip(t)+wxRow(t);
}
function renderTrip(){
  var t=cur,sc=$('#nz-sc');var tabs=[['plan','Day by day'],['inc',"What's included"],['price',t.price?'Prices':'Price'],['terms','Booking terms']];
  sc.innerHTML=head(t)+'<div class="nz-tabs" role="tablist">'+tabs.map(function(x,k){return '<button class="nz-tab" role="tab" type="button" aria-selected="'+(k===0)+'" data-tab="'+x[0]+'">'+x[1]+'</button>'}).join('')+'</div><div class="nz-panel" id="nz-panel" role="tabpanel"></div>';
  sc.scrollTop=0;$('.nz-close',sc).onclick=closeTrip;$('.nz-share',sc).onclick=function(){shareTrip(t)};
  $('.nz-save',sc).onclick=function(){toggleSave(t.slug);this.setAttribute('aria-pressed',saved.indexOf(t.slug)>-1)};
  $$('.nz-tab',sc).forEach(function(b){b.onclick=function(){$$('.nz-tab',sc).forEach(function(x){x.setAttribute('aria-selected','false')});b.setAttribute('aria-selected','true');panel(b.dataset.tab)}});
  panel('plan');foot();wxFill();
}
function panel(w){
  var t=cur,p=$('#nz-panel'),h='';
  if(w==='plan'){
    if(t.hl.length)h+='<div class="nz-hl">'+t.hl.map(function(x){return '<div><b>'+x[0]+'</b><span>'+x[1]+'</span></div>'}).join('')+'</div>';
    if(t.itin.length)h+=t.itin.map(function(d,k){return '<div class="nz-day"><div class="nz-dn">Day<br>'+(k+1)+'</div><details'+(k===0?' open':'')+'><summary>'+d.place+'<small>'+d.title+'</small></summary><p>'+d.desc+'</p><div class="nz-stay">'+(d.stay?'<span class="nz-fact">'+SVG.bed+d.stay+'</span>':'')+(d.meals?'<span class="nz-fact s">'+d.meals+'</span>':'')+'</div></details></div>'}).join('');
    else h+='<p class="nz-callout">The full day-by-day plan for this trip is on its package page.</p>';
    h+='<p class="nz-note">Every day can be changed: add a night, swap a hotel or start from another city. <a href="'+t.url+'">Open the full package page</a></p>';
  }
  if(w==='inc'){
    if(t.inc.length)h+='<p class="nz-ixh">Included</p><ul class="nz-ix inc">'+t.inc.map(function(x){return '<li>'+SVG.check+'<span>'+x+'</span></li>'}).join('')+'</ul>';
    if(t.exc.length)h+='<p class="nz-ixh" style="margin-top:20px">Not included</p><ul class="nz-ix exc">'+t.exc.map(function(x){return '<li>'+SVG.minus+'<span>'+x+'</span></li>'}).join('')+'</ul>';
    if(!t.inc.length&&!t.exc.length)h+='<p class="nz-callout">Inclusions are listed on the <a href="'+t.url+'">package page</a> and in your quote.</p>';
  }
  if(w==='price'){
    if(t.price){
      var se=season(sel.date||'');h+='<p class="nz-season'+(se.peak?' peak':'')+'"><i>'+(se.peak?'Peak':'Off-season')+'</i><span><b>'+(sel.date?'Your date '+se.label+' is in '+(se.peak?'peak season':'the off-season'):'Today ('+se.label+') is '+(se.peak?'peak season':'off-season'))+'</b>'+(se.peak?'Rates are about 25% higher until '+se.next+'. Off-season rates apply from then.':'Off-season rates apply until '+se.next+', then peak rates (about 25% higher).')+cmpNote(se)+'</span></p>';
      h+='<div class="nz-seg" id="nz-seg"><button type="button" data-p="0" aria-pressed="'+!sel.peak+'">Off-season</button><button type="button" data-p="1" aria-pressed="'+sel.peak+'">Peak</button></div>';
      h+=svLine(t);
      if(t.tiers)h+='<table class="nz-pt"><thead><tr><th>Hotel category</th><th>Per person</th><th class="nz-tot">'+totH()+'</th></tr></thead><tbody>'+TIERS.map(function(x,k){return '<tr class="'+(k===sel.tier?'sel':'')+'" data-tier="'+k+'" style="cursor:pointer"><td>'+x[0]+'<br><small style="color:var(--nz-muted);font-weight:500">'+x[2]+'</small></td><td>'+inr(t.price*x[1]*(sel.peak?PEAK:1))+'</td><td class="nz-tot">'+totC(t.price*x[1])+'</td></tr>'}).join('')+'<tr><td>Premium<br><small style="color:var(--nz-muted)">Boutique & top resorts</small></td><td>On request</td><td class="nz-tot">On request</td></tr></tbody></table>';
      else h+='<table class="nz-pt"><thead><tr><th>Package rate</th><th>Per person</th><th class="nz-tot">'+totH()+'</th></tr></thead><tbody><tr class="sel"><td>As per itinerary stays</td><td>'+inr(t.price*(sel.peak?PEAK:1))+'</td><td class="nz-tot">'+totC(t.price)+'</td></tr><tr><td>Upgraded stays</td><td>On request</td><td class="nz-tot">On request</td></tr></tbody></table>';
      h+='<p class="nz-note">Per person, twin sharing. Off-season: 1 Jul–30 Sep, 1 Nov–19 Dec, 6 Jan–14 Mar. Peak (about 25% higher): 15 Mar–30 Jun, all of October, 20 Dec–5 Jan. Sample rates reviewed 27 Sep 2026; your planner confirms the dated price for your group.</p>';
      if(t.note)h+='<p class="nz-callout">'+t.note+'</p>';
    }else{
      h+='<p class="nz-callout"><b>Price on request.</b> This trip is quoted to your exact dates, hotels and group size. Send a request and a planner replies with one clear per-person price, usually within about 2 hours.</p>'+porExtra(t);
    }
  }
  if(w==='terms')h+='<ul class="nz-ix inc"><li>'+SVG.check+'<span>A small token advance confirms the booking and locks the rate.</span></li><li>'+SVG.check+'<span>The balance is paid before the trip starts, by UPI, bank transfer or Razorpay.</span></li><li>'+SVG.check+'<span>Plans changed? Move your travel date once, to any date within 6 months of the original.</span></li><li>'+SVG.minus+'<span>The advance is non-refundable.</span></li></ul><p class="nz-note"><a href="https://suzutravels.com/cancellation-and-refund-policy/">Cancellation &amp; refund policy</a> · <a href="https://suzutravels.com/payment/">Payment &amp; booking</a></p>';
  p.innerHTML=h;
  if(w==='price'&&t.price){$$('#nz-seg button').forEach(function(b){b.onclick=function(){sel.peak=b.dataset.p==='1';panel('price');foot()}});$$('.nz-pt tr[data-tier]').forEach(function(r){r.onclick=function(){sel.tier=+r.dataset.tier;panel('price');foot()}})}
}
function nAd(){var n=+sel.adults||2;return n<1?1:n>20?20:n}
function totH(){return 'Total, '+nAd()+' adult'+(nAd()>1?'s':'')}
function totC(base){try{var per=Math.round(base*(sel.peak?PEAK:1));return inr(per*nAd())+'<small>'+inr(per)+' &times; '+nAd()+'</small>'+(+sel.kids>0?'<small>+ '+sel.kids+' child'+(sel.kids>1?'ren':'')+', by age</small>':'')}catch(e){return ''}}
function cmpNote(se){try{if(!!sel.peak===!!se.peak)return '';return '<em class="nz-cmpn">Now showing '+(sel.peak?'peak':'off-season')+' rates for comparison. '+(sel.date?'Your date':'Today')+' uses '+(se.peak?'peak':'off-season')+' rates.</em>'}catch(e){return ''}}
function porExtra(t){try{var h='<p class="nz-ixh" style="margin-top:18px">What sets your price</p><div class="nz-qf">'+
  [['Travel dates','peak weeks (15 Mar&#8211;30 Jun, all of October, 20 Dec&#8211;5 Jan) cost about 25% more'],['Hotel category','standard, deluxe or luxury stays'],['Group size','number of rooms and the cab size'],['Start city','pickup from your city, airport or station']].map(function(x){return '<p>'+SVG.check+'<b>'+x[0]+':</b> '+x[1]+'</p>'}).join('')+'</div>'+
  '<button class="nz-btn nz-btn-gold nz-qq" type="button">Get my price</button>';
  var al=D.trips.filter(function(x){return x.price&&x.region===t.region&&x.slug!==t.slug}).sort(function(a,b){return Math.abs(a.days-t.days)-Math.abs(b.days-t.days)||a.price-b.price}).slice(0,3);
  if(al.length)h+='<p class="nz-ixh" style="margin-top:22px">'+(t.regionName||'Similar')+' trips with a published price</p><ul class="nz-alt">'+al.map(function(x){return '<li><button type="button" data-alt="'+x.slug+'" aria-label="'+String(x.title).replace(/"/g,'')+', '+x.days+' days, from '+inr(x.price)+' per person. Open trip"><span><b>'+x.title+'</b><small>'+x.days+' days &#183; from '+x.start+'</small></span><em>'+inr(x.price)+'<small>per person, from</small></em></button></li>'}).join('')+'</ul><p class="nz-note">Starting rates published on each package page (off-season, twin sharing).</p>';
  return h}catch(e){return ''}}
document.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('.nz-alt button[data-alt],.nz-qq');if(!b||!cur)return;
  try{if(b.classList.contains('nz-qq')){renderBook();return}
  openTrip(b.getAttribute('data-alt'));setTimeout(function(){var tb=$('.nz-tab[data-tab="price"]');if(tb)tb.click()},0)}catch(_){}});
function svLine(t){try{if(!t.price)return '';var tn=t.tiers?TIERS[sel.tier][0]:'Package',b=Math.round(t.price*(t.tiers?TIERS[sel.tier][1]:1)),pk=Math.round(b*PEAK),sv=pk-b;if(sv<=0)return '';
  var ic='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>';
  return sel.peak?'<p class="nz-sv pk" role="note">'+ic+'<span>'+tn+' in the off-season: <b>'+inr(b)+'</b> per person, about <b>'+inr(sv)+'</b> less (about '+inr(sv*2)+' less for two). Tap <b>Off-season</b> above, or a lighter month in the strip, to see it.</span></p>'
   :'<p class="nz-sv" role="note">'+ic+'<span>Off-season saving: <b>'+inr(sv)+'</b> per person vs peak dates ('+inr(pk)+'), about '+inr(sv*2)+' for two. Same hotels, same itinerary.</span></p>'}catch(e){return ''}}
function foot(){
  var t=cur,f=$('#nz-foot');
  var left=t.price?'<small>'+(t.tiers?TIERS[sel.tier][0]:'Package')+' · '+(sel.peak?'peak':'off-season')+' · per person</small><strong>'+inr(pp(t))+'</strong>':'<small>Price</small><strong style="font-size:1.05rem">On request · ~2 hr reply</strong>';
  f.innerHTML='<div class="p">'+left+'</div><a class="nz-btn nz-btn-wa nz-ic" href="'+waLink('Hi Suzu Travels, I have a question about '+t.title+' ('+t.days+'D/'+t.nights+'N from '+t.start+').')+'" target="_blank" rel="noopener" aria-label="Ask on WhatsApp">'+SVG.wa+'</a><button class="nz-btn nz-btn-gold" type="button" id="nz-go-book">'+(t.price?'Book this trip':'Get my quote')+'</button>';
  $('#nz-go-book').onclick=renderBook;
}
function renderBook(){
  var t=cur,sc=$('#nz-sc');var d0=new Date();d0.setDate(d0.getDate()+3);var min=d0.toISOString().slice(0,10);
  var q=function(s){return String(s).replace(/"/g,'&quot;')};
  sc.innerHTML='<div class="nz-panel" style="display:grid;gap:16px;padding-top:22px">'+
   '<div style="display:flex;justify-content:space-between;align-items:center"><button class="nz-link" type="button" id="nz-bk-back">← Back to trip</button><button class="nz-close" type="button" aria-label="Close" style="position:static">'+SVG.x+'</button></div>'+
   '<div><span class="nz-eyebrow">'+(t.price?'Booking request':'Quote request')+'</span><h2 id="nz-sh-title" style="font-size:1.5rem;margin-top:6px">'+t.title+'</h2><p class="nz-note">'+t.days+' days · '+t.nights+' nights · from '+t.start+'</p></div>'+
   '<div class="nz-row2"><div class="nz-field"><label for="nz-b-date">Travel date</label><input id="nz-b-date" type="date" min="'+min+'" value="'+sel.date+'"></div>'+
   (t.tiers?'<div class="nz-field"><label for="nz-b-tier">Hotels</label><select id="nz-b-tier">'+TIERS.map(function(x,k){return '<option value="'+k+'"'+(k===sel.tier?' selected':'')+'>'+x[0]+' ('+x[2]+')</option>'}).join('')+'</select></div>':'<div class="nz-field"><label for="nz-b-hotel">Hotels</label><select id="nz-b-hotel"><option>Standard (3★)</option><option>Deluxe (4★)</option><option>Luxury (5★)</option><option>Suggest for my budget</option></select></div>')+'</div>'+
   '<div class="nz-row2"><div class="nz-field"><label for="nz-b-ad">Adults</label><select id="nz-b-ad">'+[1,2,3,4,5,6,7,8,9,10,12,15,20,30].map(function(n){return '<option'+(n===sel.adults?' selected':'')+'>'+n+'</option>'}).join('')+'</select></div>'+
   '<div class="nz-field"><label for="nz-b-kid">Children</label><select id="nz-b-kid">'+[0,1,2,3,4].map(function(n){return '<option'+(n===sel.kids?' selected':'')+'>'+n+'</option>'}).join('')+'</select></div></div>'+
   '<div class="nz-sum" id="nz-b-sum"></div>'+
   '<div class="nz-row2"><div class="nz-field"><label for="nz-b-name">Your name</label><input id="nz-b-name" autocomplete="name" value="'+q(sel.name)+'"></div><div class="nz-field"><label for="nz-b-phone">Mobile number</label><input id="nz-b-phone" type="tel" inputmode="tel" autocomplete="tel" value="'+q(sel.phone)+'"></div></div>'+
   '<p class="nz-err" id="nz-b-err" hidden>Add your name and a 10-digit Indian mobile number so your planner can reach you.</p>'+
   '<p class="nz-note">Your planner checks hotels for your date and replies with the confirmed price and a payment link for the token advance. Nothing is charged now.</p></div>';
  sc.scrollTop=0;$('#nz-bk-back').onclick=renderTrip;$('.nz-close',sc).onclick=closeTrip;
  function upd(){
    sel.date=$('#nz-b-date').value;if(t.tiers)sel.tier=+$('#nz-b-tier').value;sel.adults=+$('#nz-b-ad').value;sel.kids=+$('#nz-b-kid').value;sel.name=$('#nz-b-name').value.trim();sel.phone=$('#nz-b-phone').value.trim();
    var pk=isPeak(sel.date);if(pk!==null)sel.peak=pk;
    var per=pp(t),tot=per*sel.adults,hotel=t.tiers?TIERS[sel.tier][0]:($('#nz-b-hotel')?$('#nz-b-hotel').value:'');
    $('#nz-b-sum').innerHTML=t.price?('<div class="l"><span>'+(t.tiers?TIERS[sel.tier][0]:'Package')+' · '+(sel.peak?'peak':'off-season')+(sel.date?'':' (pick a date)')+'</span><span>'+inr(per)+' × '+sel.adults+'</span></div>'+(sel.kids?'<div class="l"><span>'+sel.kids+' child'+(sel.kids>1?'ren':'')+'</span><span>quoted by age</span></div>':'')+'<div class="l" style="align-items:end"><span>Estimated total</span><span class="t">'+inr(tot)+'</span></div>')
      :'<div class="l"><span>'+sel.adults+' adult'+(sel.adults>1?'s':'')+(sel.kids?' + '+sel.kids+' child'+(sel.kids>1?'ren':''):'')+' · '+hotel+'</span><span>Quote in ~2 hrs</span></div>';
    var msg='Hi Suzu Travels, I would like to '+(t.price?'book':'get a quote for')+':\n'+t.title+' ('+t.days+'D/'+t.nights+'N from '+t.start+')\nDate: '+(sel.date||'flexible')+'\nTravellers: '+sel.adults+' adult(s)'+(sel.kids?', '+sel.kids+' child(ren)':'')+'\nHotels: '+hotel+(t.price?'\nEstimate seen: '+inr(per)+' per person ('+(sel.peak?'peak':'off-season')+')':'')+'\nName: '+(sel.name||'-')+'\nMobile: '+(sel.phone||'-');
    $('#nz-foot').innerHTML='<div class="p">'+(t.price?'<small>Estimated total · '+sel.adults+' adult'+(sel.adults>1?'s':'')+'</small><strong>'+inr(tot)+'</strong>':'<small>Your quote</small><strong style="font-size:1.05rem">Free · no obligation</strong>')+'</div><a class="nz-btn nz-btn-wa" id="nz-b-send" href="'+waLink(msg)+'" target="_blank" rel="noopener">'+SVG.wa+' Send on WhatsApp</a>';
    $('#nz-b-send').onclick=function(e){var ok=sel.name.length>1&&phoneOk(sel.phone);$('#nz-b-err').hidden=ok;if(!ok){e.preventDefault();(sel.name.length>1?$('#nz-b-phone'):$('#nz-b-name')).focus();return}
      postLead({name:sel.name,phone:sel.phone,date:sel.date,dest:(t.price?'Booking request: ':'Quote request: ')+t.title,msg:msg});toast('Opening WhatsApp with your request')};
  }
  $$('input,select',sc).forEach(function(el){el.addEventListener('input',upd);el.addEventListener('change',upd)});upd();
  setTimeout(function(){$('#nz-b-date').focus()},40);
}
/* deep link: #trip-<slug> */
function fromHash(){var hh=(location.hash||'').replace(/^#trip[-=]/,'');if(BY[hh]&&(!cur||cur.slug!==hh||$('#nz-sheet').hidden))openTrip(hh)}
fromHash();window.addEventListener('hashchange',fromHash);
/* nz-trip-date 2026-12-18: other blocks can open a trip for a travel date, so the sheet shows that date's rate */
document.addEventListener('nz-trip-date',function(e){var d=e.detail||{};if(!BY[d.slug]||!/^\d{4}-\d\d-\d\d$/.test(d.date||''))return;e.preventDefault();sel.date=d.date;openTrip(d.slug)});

setTimeout(function(){
/* ================= GUEST STORIES ================= */
(function(){var W=$('.nz-stories');if(!W)return;function load(){$$('.nz-vid video[data-src]',W).forEach(function(v){if(!v.getAttribute('src')){v.preload='metadata';v.src=v.getAttribute('data-src')}})}
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();load()}},{rootMargin:'600px 0px'});io.observe(W)}else load()})();
$$('.nz-vid').forEach(function(card){
  var v=card.querySelector('video'),b=card.querySelector('.ov');
  b.addEventListener('click',function(){$$('.nz-vid video').forEach(function(o){if(o!==v){o.pause();o.closest('.nz-vid').classList.remove('playing')}});
    if(v.getAttribute('data-src')&&!v.getAttribute('src')){v.src=v.getAttribute('data-src')}
    v.controls=true;card.classList.add('playing');var p=v.play();if(p&&p.catch)p.catch(function(){})});
  v.addEventListener('ended',function(){card.classList.remove('playing');v.controls=false});
});

/* ================= 2026-10-08: COMPARE TRIPS (max 3) ================= */
var CMP=[],CMPI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="7" height="16" rx="2"/><rect x="14" y="4" width="7" height="16" rx="2"/></svg>';
function cimg(t){var im=$('#nz-grid .nz-card[data-slug="'+t.slug+'"] img');return im?(im.currentSrc||im.getAttribute('src')):t.img}
var bar=document.createElement('div');bar.className='nz nz-cmpbar off';bar.id='nz-cmpbar';bar.setAttribute('role','region');bar.setAttribute('aria-label','Compare trips');
bar.innerHTML='<div class="th"></div><div class="tx" aria-live="polite"></div><button class="nz-btn nz-btn-gold" type="button" id="nz-cmp-go">Compare</button><button class="x" type="button" aria-label="Clear comparison">'+SVG.x+'</button>';
document.body.appendChild(bar);
function paintCmp(){
  $$('.nz-cmp-t').forEach(function(b){var on=CMP.indexOf(b.dataset.slug)>-1;b.setAttribute('aria-pressed',on?'true':'false');b.lastChild.textContent=on?'Added':'Compare'});
  bar.classList.toggle('off',!CMP.length);document.documentElement.classList.toggle('nz-cmp-on',!!CMP.length);
  $('.th',bar).innerHTML=CMP.map(function(k){return '<img src="'+cimg(BY[k])+'" alt="" width="36" height="36" decoding="async">'}).join('');
  $('.tx',bar).innerHTML='<b>'+CMP.length+' of 3 selected</b><span>'+(CMP.length<2?'Add one more trip to compare':'Ready to compare')+'</span>';
  var g=$('#nz-cmp-go');g.disabled=CMP.length<2;g.textContent=CMP.length<2?'Compare':'Compare '+CMP.length;
}
function toggleCmp(slug){var k=CMP.indexOf(slug);if(k>-1)CMP.splice(k,1);else{if(CMP.length>=3){toast('You can compare up to 3 trips');return}CMP.push(slug);if(CMP.length===1)toast('Added. Pick 1 or 2 more to compare.')}paintCmp()}
$$('#nz-grid .nz-card').forEach(function(c){var b=$('.nz-body',c),f=$('.nz-facts',c),t=BY[c.dataset.slug];if(!b||!t)return;
  var btn=document.createElement('button');btn.type='button';btn.className='nz-cmp-t';btn.dataset.slug=t.slug;btn.setAttribute('aria-pressed','false');btn.setAttribute('aria-label','Compare '+t.title);
  btn.innerHTML=CMPI+'<span>Compare</span>';btn.addEventListener('click',function(){toggleCmp(t.slug)});
  if(f&&f.nextSibling)b.insertBefore(btn,f.nextSibling);else b.appendChild(btn)});
$('.x',bar).addEventListener('click',function(){CMP=[];paintCmp()});
$('#nz-cmp-go').addEventListener('click',function(){if(CMP.length>1)openCompare()});
function openCompare(){if(!NZX){var _a=arguments,_f=openCompare;nzLoadX().then(function(){_f.apply(null,_a)},function(){});return}
  cur=null;lastFocus=document.activeElement;renderCompare();
  var sh=$('#nz-sheet'),sc=$('#nz-scrim');sh.hidden=false;sc.hidden=false;requestAnimationFrame(function(){sh.classList.add('on');sc.classList.add('on')});
  document.documentElement.style.overflow='hidden';document.documentElement.classList.add('nz-open');setTimeout(function(){var c=$('.nz-close',sh);if(c)c.focus()},60)}
function renderCompare(){
  var L=CMP.map(function(k){return BY[k]}),sc=$('#nz-sc'),se=season('');
  var priced=L.filter(function(t){return t.price}),lo=priced.length>1?Math.min.apply(null,priced.map(function(t){return t.price})):0;
  var sd=Math.min.apply(null,L.map(function(t){return t.days}));if(L.every(function(t){return t.days===sd}))sd=-1;
  function row(lbl,fn){return '<tr><th scope="row">'+lbl+'</th>'+L.map(function(t){return '<td>'+fn(t)+'</td>'}).join('')+'</tr>'}
  var h='<div class="nz-panel" style="display:grid;gap:14px;padding-top:22px">'+
   '<div style="display:flex;justify-content:space-between;align-items:center"><span class="nz-eyebrow">Compare trips</span><button class="nz-close" type="button" aria-label="Close" style="position:static">'+SVG.x+'</button></div>'+
   '<h2 id="nz-sh-title" style="font-size:1.45rem">'+L.length+' trips, side by side</h2>'+
   '<p class="nz-note">Prices are each package page’s published starting rate, per person on twin sharing. Today ('+se.label+') is '+(se.peak?'peak season, so expect the peak row':'off-season, so the “from” rate applies')+' until '+se.next+'.</p>'+
   '<div class="nz-cmpw"><table class="nz-cmptb"><thead><tr><td></td>'+L.map(function(t){return '<th scope="col"><img src="'+cimg(t)+'" alt="'+t.alt.replace(/"/g,'&quot;')+'" loading="lazy" decoding="async"><b>'+t.title+'</b><button class="rm" type="button" data-rm="'+t.slug+'">Remove</button></th>'}).join('')+'</tr></thead><tbody>'+
   row('Price from',function(t){return t.price?'<span class="pr">'+inr(t.price)+'</span>'+(lo&&t.price===lo?'<br><span class="tag">Lowest here</span>':''):'<b>Price on request</b><br><small style="color:var(--nz-muted)">Quoted in ~2 hrs</small>'})+
   row('Peak season',function(t){return t.price?inr(t.price*PEAK)+'<br><small style="color:var(--nz-muted)">15 Mar–30 Jun, Oct, 20 Dec–5 Jan</small>':'—'})+
   row('Hotels',function(t){return t.price?(t.tiers?'Deluxe '+inr(t.price)+'<br>Super Deluxe '+inr(t.price*1.18)+'<br>Luxury '+inr(t.price*1.35):'As per itinerary'):'Your choice, 3★ to 5★'})+
   row('Duration',function(t){return '<b>'+t.days+'D / '+t.nights+'N</b>'+(L.length>1&&t.days===sd?'<br><span class="tag">Shortest</span>':'')})+
   row('Starts',function(t){return t.start})+
   row('Region',function(t){return t.regionName})+
   row('Route',function(t){return t.route.length?t.route.join(' → '):'—'})+
   row('Highest point',function(t){return t.top?t.top[0]+'<br>'+t.top[1].toLocaleString('en-IN')+' m':'—'})+
   row('Best season',function(t){return t.season})+
   row('Included',function(t){return t.inc.length?'<ul>'+t.inc.slice(0,5).map(function(x){return '<li>'+SVG.check+'<span>'+x+'</span></li>'}).join('')+'</ul>':'<a href="'+t.url+'">See package page</a>'})+
   row('',function(t){return '<button class="nz-btn nz-btn-ink" type="button" data-cv="'+t.slug+'">View trip</button><a class="pg" href="'+t.url+'">Package page →</a>'})+
   '</tbody></table></div>'+
   '<p class="nz-note">Booking terms are the same for every trip: a small token advance locks the rate, the balance is paid before the trip, and one date change is allowed within 6 months. The advance is non-refundable.</p></div>';
  sc.innerHTML=h;sc.scrollTop=0;$('.nz-close',sc).onclick=closeTrip;
  $$('[data-rm]',sc).forEach(function(b){b.onclick=function(){toggleCmp(b.dataset.rm);if(CMP.length<2){closeTrip();return}renderCompare()}});
  $$('[data-cv]',sc).forEach(function(b){b.onclick=function(){var lf=lastFocus;openTrip(b.dataset.cv);lastFocus=lf}});
  var msg='Hi Suzu Travels, I am comparing these trips:\n'+L.map(function(t,k){return (k+1)+'. '+t.title+' ('+t.days+'D/'+t.nights+'N from '+t.start+')'+(t.price?' from '+inr(t.price)+' pp':'')}).join('\n')+'\nWhich one suits my dates best?';
  $('#nz-foot').innerHTML='<div class="p"><small>Comparing</small><strong>'+L.length+' trips</strong></div><a class="nz-btn nz-btn-wa" href="'+waLink(msg)+'" target="_blank" rel="noopener">'+SVG.wa+' Ask which suits me</a>';
}
paintCmp();

/* ================= 2026-10-08: EXPLORE-MORE sync with region tabs ================= */
(function(){var X=$('#nz-explore');if(!X)return;var MAP={himachal:'himachal',kashmir:'kashmir',ladakh:'kashmir',uttarakhand:'spiritual',spiritual:'spiritual',rajasthan:'beach',goa:'beach',kerala:'beach'};
  function sync(r){var g=MAP[r]||'';$$('.nz-xc',X).forEach(function(c){c.classList.toggle('on',c.dataset.g===g)});
    var c=g&&$('.nz-xc[data-g="'+g+'"]',X),rail=$('.nz-xg',X);if(c&&rail&&rail.scrollWidth>rail.clientWidth+4)rail.scrollTo({left:c.offsetLeft-rail.firstElementChild.offsetLeft,behavior:reduce?'auto':'smooth'})}
  $$('.nz-reg').forEach(function(b){b.addEventListener('click',function(){sync(b.dataset.r)})});})();

},0);
}
(function(){var done=false;function go(){if(done)return;done=true;setTimeout(nzRest,0)}if(document.readyState==='complete')go();else addEventListener('load',go);setTimeout(go,6000)})();
})();
