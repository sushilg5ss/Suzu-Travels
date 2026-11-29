# Builds widget.html for <!--szt:planner-matches--> on hub 11411 (inserted right after <!--/szv:skin-->).
# Guide links come only from live.json paths; tour titles + "from" prices are READ from the page's own .lp-card (no numbers typed).
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
live = json.load(open(os.path.join(H, '..', '..', '..', 'live.json')))
def g(slug):
    v = live[slug]; return [v['path'], v['label'].replace(' & ', ' and ')]
# chip value first word -> [card keyword regex source, [guides]]
M = {
 'Golden':   ['Golden Triangle|Agra', [g('golden-triangle-itinerary-7-days'), g('taj-mahal-tour-from-delhi'), g('agra-to-jaipur'), g('orchha')]],
 'Himachal': ['Shimla|Manali|Dharamshala', [g('himachal-10-day-itinerary'), g('best-time-to-visit-himachal'), g('spiti-valley-trip-guide')]],
 'Kashmir':  ['Kashmir|Srinagar', [g('kashmir-7-day-itinerary'), g('best-time-to-visit-kashmir'), g('gulmarg-ski-holiday')]],
 'Rishikesh':['Rishikesh|Haridwar', [g('rishikesh-yoga-retreat-guide'), g('kumbh-mela-tour')]],
 'Char':     ['Char Dham', [g('char-dham-yatra-for-nri')]],
 'Varanasi': ['Varanasi', [g('varanasi-trip-guide'), g('kumbh-mela-tour'), g('khajuraho-temples'), g('orchha')]],
 'Rajasthan':['Udaipur|Jodhpur|Jaisalmer|Rajasthan', [g('rajasthan-tour'), g('jaisalmer'), g('agra-to-jaipur')]],
 'Darjeeling':['Darjeeling|Sikkim|Gangtok', [g('darjeeling-sikkim-tour'), g('best-time-to-visit-india')]],
 'Andaman':  ['Andaman|Havelock|Port Blair', [g('andaman-islands'), g('best-time-to-visit-india'), g('goa-holiday')]],
 'Amritsar': ['Amritsar', [g('amritsar-golden-temple-tour'), g('india-2-week-itinerary')]],
 'Ladakh':   ['Ladakh|Leh', [g('ladakh-trip-guide'), g('spiti-valley-trip-guide')]],
 'Kerala':   ['Kerala', [g('kerala-tour'), g('south-india-tour'), g('ayurveda-retreat-kerala')]],
 'Goa':      ['Goa', [g('goa-holiday'), g('south-india-tour'), g('hampi')]],
 'South':    ['South India|Tamil Nadu|Hampi|Karnataka', [g('south-india-tour'), g('hampi'), g('kerala-tour')]],
 'Not':      ['', [g('first-time-india-travel-guide'), g('best-time-to-visit-india'), g('india-trip-cost')]],
}
# Map refreshed 2026-11-21 (TRUST_BACKLOG row 39): each region now points first to its own dedicated live page.
# 2026-11-24 (row 41): 'South' chip (South India: Tamil Nadu · Hampi) + Hampi added to Goa.
# 2026-11-25 (row 42): 'Darjeeling · Sikkim' chip + map entry; Jaisalmer guide 2nd under Rajasthan (tiger-safari dropped from Rajasthan).
# 2026-11-26 (row 43): 'Andaman Islands' chip + map entry (andaman-islands, best-time-to-visit-india, goa-holiday).
# 2026-11-28 (row 44): Orchha (live 24 Nov) as 4th guide under Golden Triangle + Varanasi; JS loop q<4 so a single chip can show 4.
# 2026-11-29 (row 45): 'For your month' link from the Arrival month select — month guides (Jan/Mar/Dec) else the festivals calendar; live.json only.
MO = {m: g('india-in-' + m.lower()) for m in ['January', 'March', 'December']}
for m in ['February', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November']:
    MO[m] = g('india-festivals-calendar')
# Guides are taken round-robin per chip (JS loop q<4); max 4 links total across chips.
css = ("<style>.szj{margin:0 0 12px;padding:10px 12px;border-radius:14px;background:#F4EEDD;border:1px solid #E6DCC0;font-family:'Plus Jakarta Sans',system-ui,sans-serif}"
"#szpForm .szj b.t{display:block;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#8A6A12;margin:0 0 6px}"
".szj .szj-l{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px}.szj .szj-l:last-child{margin:0}"
".szj a{display:inline-block;max-width:100%;font-size:12.5px;font-weight:700;line-height:1.3;text-decoration:none;border-radius:10px;padding:6px 9px}"
".szj a.tr{background:#0E1B14;color:#F0D57A}.szj a.tr i{font-style:normal;color:#fff;font-weight:600}"
".szj a.gd{background:#fff;color:#0E1B14;border:1px solid #DCD6C6}.szj a:hover{opacity:.88}"
".szj em{display:block;font-style:normal;font-size:12px;color:#55645A;line-height:1.4}"
".lp-card.szj-hi{outline:3px solid #E2C158;outline-offset:3px;transition:outline-color .4s}</style>")
js = """<script>(function(){var f=document.getElementById('szpForm');if(!f){return;}var ch=f.querySelector('.szp-chips');if(!ch){return;}var M=%s;var MO=%s;var box=document.createElement('div');box.className='szj';box.setAttribute('aria-live','polite');ch.parentNode.insertBefore(box,ch.nextSibling);var cards=[];function el(t,c,x){var e=document.createElement(t);if(c){e.className=c;}if(x){e.textContent=x;}return e;}function draw(){var c=f.querySelectorAll('input[name=r]'),keys=[];for(var i=0;i<c.length;i++){if(c[i].checked){keys.push(String(c[i].value).split(' ')[0]);}}box.innerHTML='';cards=document.querySelectorAll('.lp-card');if(!keys.length){keys=['Not'];}var tours=[],seen={},gds=[],gs={};for(var k=0;k<keys.length;k++){var m=M[keys[k]];if(!m){continue;}if(m[0]){var re=new RegExp(m[0]);for(var j=0;j<cards.length;j++){var h=cards[j].querySelector('h3');var p=cards[j].querySelector('h3 + p, .in > p');var txt=(h?h.textContent:'')+' '+(p?p.textContent:'');if(re.test(txt)){if(!seen[j]){seen[j]=1;tours.push(j);}}}}}for(var q=0;q<4;q++){for(var k2=0;k2<keys.length;k2++){var m2=M[keys[k2]];if(!m2){continue;}var it=m2[1][q];if(!it){continue;}if(!gs[it[0]]){gs[it[0]]=1;gds.push(it);}}}box.appendChild(el('b','t','Matching tours on this page'));var l1=el('div','szj-l');if(tours.length){for(var t=0;t<tours.length;t++){(function(n){var cd=cards[n],h=cd.querySelector('h3'),pr=cd.querySelector('.lp-price b'),a=el('a','tr',h?h.textContent.trim():'Tour');a.href='#';if(pr){var s=el('i','',' · from '+pr.textContent.trim());a.appendChild(s);}a.addEventListener('click',function(e){e.preventDefault();cd.scrollIntoView({behavior:'smooth',block:'center'});cd.classList.add('szj-hi');setTimeout(function(){cd.classList.remove('szj-hi');},2600);});l1.appendChild(a);})(tours[t]);}box.appendChild(l1);}else{box.appendChild(el('em','','No ready-made tour for this mix yet. Send it to us and we plan it from scratch, with a US$ quote.'));}if(gds.length){box.appendChild(el('b','t','Read before you go'));var l2=el('div','szj-l');for(var r=0;r<gds.length;r++){if(r>3){break;}var a2=el('a','gd',gds[r][1]);a2.href=gds[r][0];l2.appendChild(a2);}box.appendChild(l2);}var ms=f.querySelector('select[name=m]');var mk=ms?String(ms.value).split(' ')[0]:'';var mg=MO[mk];if(mg){box.appendChild(el('b','t','For your month'));var l3=el('div','szj-l');var a3=el('a','gd','Read: '+mg[1]);a3.href=mg[0];l3.appendChild(a3);box.appendChild(l3);}}f.addEventListener('change',draw);draw();document.addEventListener('DOMContentLoaded',draw);})();</script>""" % (json.dumps(M, ensure_ascii=False), json.dumps(MO, ensure_ascii=False))
out = '<!--szt:planner-matches-->' + css + js + '<!--/szt:planner-matches-->'
assert '&' not in out and '//' not in out, 'wpautop trap'
open(os.path.join(H, 'widget.html'), 'w').write(out)
print(len(out))
