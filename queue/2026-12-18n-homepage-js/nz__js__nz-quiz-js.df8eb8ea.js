
(function(){
  var root=document.getElementById('nz-quiz');if(!root)return;
  var WA='919816746566',ans={who:'',dur:'',bud:''},TR=null;
  var MN=['January','February','March','April','May','June','July','August','September','October','November','December'];
  var WHO={couple:['couple','honeymoon'],family:['family'],friends:['adventure','offbeat','biking'],pilgrimage:['pilgrimage'],snow:['snow'],beach:['beach','heritage']};
  var WHOL={couple:'Couple',family:'Family',friends:'Friends · adventure',pilgrimage:'Pilgrimage',snow:'Snow lovers',beach:'Beach & heritage'};
  var CAP={u15:15000,u25:25000,u40:40000};
  function $(q,c){return (c||root).querySelector(q)}
  function esc(x){return String(x==null?'':x).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function inr(n){return '₹'+Number(n).toLocaleString('en-IN')}
  function trips(){if(TR)return TR;try{TR=JSON.parse(document.getElementById('nz-data').textContent).trips||[]}catch(e){TR=[]}return TR}
  /* Peak = 15 Mar–30 Jun, all of October, 20 Dec–5 Jan (house rule, rates x1.25) */
  function season(m){if(!m)return null;m=+m;if(m===4||m===5||m===6||m===10)return{c:'',t:'Peak season — rates are higher than the “from” price'};
    if(m===3)return{c:'',t:'Peak from 15 March — rates rise after that date'};
    if(m===12)return{c:'',t:'Peak from 20 December (New Year week)'};
    if(m===1)return{c:'off',t:'Off-season after 5 January — good value'};
    return{c:'off',t:'Off-season month — good value'}}
  function durOk(t,d){return !d||(d==='s'?t.days<=4:d==='m'?(t.days>=5&&t.days<=7):t.days>=8)}
  function pick(month){
    var list=trips(),out=[],cap=CAP[ans.bud]||0,wt=WHO[ans.who]||null;
    list.forEach(function(t,i){
      var why=[],sc=0;
      if(wt){if(!t.themes.some(function(x){return wt.indexOf(x)>-1}))return;sc+=4;why.push(WHOL[ans.who])}
      if(month){if((t.months||[]).indexOf(+month)<0)return;sc+=3;why.push('Runs in '+MN[month-1])}
      if(ans.dur){if(durOk(t,ans.dur)){sc+=3;why.push(t.days+' days')}else sc-=2}
      if(cap){if(t.price){if(t.price>cap)return;sc+=3;why.push('Within budget')}else sc-=1}
      if(t.price)sc+=1;if(t.badge)sc+=.5;
      out.push({t:t,s:sc-i*.001,why:why});
    });
    out.sort(function(a,b){return b.s-a.s});
    var res=[],seen={};                          /* prefer 3 different regions */
    out.forEach(function(o){if(res.length<3&&!seen[o.t.region]){res.push(o);seen[o.t.region]=1}});
    out.forEach(function(o){if(res.length<3&&res.indexOf(o)<0)res.push(o)});
    return {res:res,n:out.length};
  }
  function img(t){var c=document.querySelector('.nz-card[data-slug="'+t.slug+'"] img');return (c&&(c.currentSrc||c.src))||t.img}
  function show(){
    var month=$('#nz-qz-month').value,r=pick(month),box=$('#nz-qz-out');
    if(!r.res.length){box.innerHTML='<p class="nz-qz-sum">No exact match for that mix — our planner can still build it for you.</p><div class="nz-qz-acts"><a class="nz-btn nz-btn-wa" target="_blank" rel="noopener" href="https://wa.me/'+WA+'?text='+encodeURIComponent('Hi Suzu Travels, please suggest a trip for: '+summary(month)+'.')+'">Ask our planner on WhatsApp</a></div>';box.hidden=false;$('#nz-qz-reset').hidden=false;return}
    var ss=season(month),h='<div class="nz-qz-sum"><span>Best 3 of '+r.n+' matching trips</span>'+(ss?'<span class="nz-qz-ssn '+ss.c+'">'+esc(MN[month-1])+': '+esc(ss.t)+'</span>':'')+'</div><ul class="nz-qz-res">';
    r.res.forEach(function(o){var t=o.t;
      h+='<li style="--c:'+esc(t.color||'var(--nz-emerald)')+'"><img src="'+esc(img(t))+'" alt="'+esc(t.alt||t.title)+'" loading="lazy" decoding="async" width="768" height="432">'+
        '<div class="nz-qz-b"><p class="m"><span class="r">'+esc(t.regionName)+'</span><span>'+t.days+'D / '+t.nights+'N</span><span>from '+esc(t.start)+'</span></p>'+
        '<h3><a href="'+esc(t.url)+'">'+esc(t.title)+'</a></h3>'+
        (o.why.length?'<p class="nz-qz-why">'+o.why.map(function(w){return '<span>'+esc(w)+'</span>'}).join('')+'</p>':'')+
        '<div class="nz-qz-pr"><div>'+(t.price?'<small>from, per person · twin sharing</small><strong>'+inr(t.price)+'</strong>':'<small>Quoted to your dates</small><strong>Price on request</strong>')+'</div>'+
        '<a class="nz-btn nz-btn-ink" href="#trip-'+esc(t.slug)+'" aria-label="View trip: '+esc(t.title)+'">View trip</a></div></div></li>'});
    h+='</ul><div class="nz-qz-acts"><a class="nz-btn nz-btn-wa" id="nz-qz-wa" target="_blank" rel="noopener" href="https://wa.me/'+WA+'?text='+encodeURIComponent('Hi Suzu Travels, the trip finder suggested: '+r.res.map(function(o){return o.t.title+' ('+o.t.days+'D/'+o.t.nights+'N)'}).join(', ')+'. My answers: '+summary(month)+'. Please share the best option and price for my dates.')+'">Ask about these 3 on WhatsApp</a>'+
      '<a class="nz-btn nz-btn-line" href="#tour-packages">Browse all trips</a></div>'+
      '<p class="nz-qz-note">A small token advance locks the rate; the balance is due before the trip. “From” prices are the published starting rate per person — your planner confirms the exact quote.</p>';
    box.innerHTML=h;box.hidden=false;$('#nz-qz-reset').hidden=false;
    try{var y=box.getBoundingClientRect().top;if(y>window.innerHeight*.7)box.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})}catch(e){}
  }
  function summary(month){var a=[];if(ans.who)a.push(WHOL[ans.who]);if(month)a.push(MN[month-1]);if(ans.dur)a.push({s:'up to 4 days',m:'5-7 days',l:'8+ days'}[ans.dur]);if(ans.bud)a.push(ans.bud==='any'?'flexible budget':'budget under '+inr(CAP[ans.bud])+' pp');return a.join(', ')||'open to ideas'}
  root.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-q]');
    if(b){var k=b.getAttribute('data-q'),v=b.getAttribute('data-v'),on=ans[k]!==v;ans[k]=on?v:'';
      root.querySelectorAll('[data-q="'+k+'"]').forEach(function(x){x.setAttribute('aria-pressed',String(on&&x===b))});return}
    if(e.target.closest&&e.target.closest('#nz-qz-show')){show();return}
    if(e.target.closest&&e.target.closest('#nz-qz-reset')){ans={who:'',dur:'',bud:''};root.querySelectorAll('[data-q]').forEach(function(x){x.setAttribute('aria-pressed','false')});
      $('#nz-qz-month').value=String(new Date().getMonth()+1);var o=$('#nz-qz-out');o.hidden=true;o.innerHTML='';$('#nz-qz-reset').hidden=true}
  });
  try{$('#nz-qz-month').value=String(new Date().getMonth()+1)}catch(e){}
})();
