import json,re,hashlib
def rep(s,a,b):
    assert s.count(a)==1,(a[:60],s.count(a)); return s.replace(a,b)
def faq_add(s,qs):
    # visible: before <script; json: append
    vis=''.join(f'<h3>{q}</h3>\n<p>{a}</p>\n' for q,a in qs)
    i=s.index('<script type="application/ld+json">')
    s=s[:i]+vis+s[i:]
    m=re.search(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)
    d=json.loads(m.group(1))
    for q,a in qs: d['mainEntity'].append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}})
    js=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    s=s[:m.start(1)]+js+s[m.end(1):]
    return s,len(d['mainEntity'])

# ---------- 10914 ----------
s=open('10914-orig.html').read()
s=rep(s,'<em>Updated: October 2026 — bus fares, the new four-lane road time, Atal Tunnel and Rohtang notes re-checked.</em>',
'<em>Updated: December 2026 — winter road rules beyond Solang, Rohtang winter closure, Christmas–New Year rush and the January carnival dates added.</em>')
old=s[s.index('<p><strong>Season note (as of 17 October 2026):</strong>'):]
old=old[:old.index('</p>')+4]
s=rep(s,old,'<p><strong>Winter note (as of 26 December 2026):</strong> Rohtang Pass is closed for the winter; the Manali SDM confirmed the closure after the 4–5 December snowfall, which left about a foot of snow near the Atal Tunnel. During that spell police allowed only 4×4 vehicles beyond Marhi, ran the tunnel one way, and more than 200 vehicles were stuck overnight between the tunnel and Solang Nala (PTI, 5 December 2026). Expect the same pattern after every fresh snowfall until March: a sedan may have to stop at Solang, and the Sissu leg goes ahead only in a 4×4. Check our <a href="https://suzutravels.com/rohtang-pass-permit-himachal-road-status/">Rohtang permit and road status page</a> the evening before Day 2.</p>')
s=rep(s,'Be back in Manali by dark: the tunnel approach gets slow with evening traffic and closes in heavy snow. <strong>Overnight:</strong> Manali.</p>',
'Be back in Manali by dark: the tunnel approach gets slow with evening traffic and closes in heavy snow. <strong>December to March:</strong> leave by 7.30 am, because Christmas–New Year and weekend traffic queues for hours between Palchan and Solang; if snow has fallen, hire a 4×4 from the taxi union for the Sissu leg or keep the day to Solang. <strong>Overnight:</strong> Manali.</p>')
s=rep(s,'lower rates after Diwali (8 November 2026); Rohtang closes late November.','lower rates once the Diwali holidays end; Rohtang closes for winter with the first heavy snow (it shut in early December in 2026).')
s=rep(s,'<li><strong>December to February:</strong> snow season; town snow is likeliest in January, Christmas–New Year rates are the year\'s highest, and the Atal Tunnel shuts for spells during storms.</li>',
'<li><strong>December to February:</strong> snow season; town snow is likeliest in January, Christmas–New Year rates are the year\'s highest, and after each snowfall only 4×4 vehicles go beyond Solang until the road is cleared. The Manali Winter Carnival runs 8–12 January 2027, so book that week early too.</li>')
winter='''<h2>Can You Do a Budget Manali Trip in Winter?</h2>
<p><strong>Yes, and early December, the second half of January and February are among the cheapest weeks of the year</strong>, as long as you avoid 24 December to 2 January, long weekends and the carnival week (8–12 January 2027). What changes in winter is the sightseeing, not the bus: the Volvo runs all season, but snow days push the Solang–Sissu loop into a 4×4 and add waiting time.</p>
<table>
<tbody>
<tr><th>What changes</th><th>Summer and autumn</th><th>December to February</th></tr>
<tr><td>Solang and Sissu</td><td>Any car or shared cab</td><td>4×4 only beyond Solang after snowfall; the loop can stop at Solang</td></tr>
<tr><td>Rohtang Pass</td><td>Open with an online permit (around May to November)</td><td>Closed for winter</td></tr>
<tr><td>Room rates</td><td>Highest in May–June</td><td>Highest 24 December–2 January; lowest in early December and February</td></tr>
<tr><td>Snow</td><td>Only on the passes</td><td>Solang usually white from late December; town snow likeliest in January</td></tr>
<tr><td>Extra spend</td><td>Paragliding, river rafting</td><td>Thermals, gloves, snow boots (hire at Solang), 4×4 fare on snow days</td></tr>
</tbody>
</table>
<p>For a winter budget trip, keep Day 2 flexible: if the tunnel is shut or 4×4-only, spend the morning at Solang and the afternoon at Naggar or the Kullu river stretch, and try Sissu again on Day 3 if the road reopens.</p>

<h2>Is 3 Days Enough for Manali?</h2>'''
s=rep(s,'<h2>Is 3 Days Enough for Manali?</h2>',winter)
s,n1=faq_add(s,[
("Can I do a budget Manali trip in December or January?","Yes. Early December, the second half of January and February are among the cheapest weeks for rooms, and the HRTC Volvo runs all winter. Avoid 24 December to 2 January and the Manali Winter Carnival (8–12 January 2027), when rates peak. After each snowfall only 4×4 vehicles are allowed beyond Solang, so keep the Atal Tunnel and Sissu day flexible."),
("Is the Atal Tunnel open in winter?","Usually yes, but not every day. After heavy snow the road beyond Solang is closed or opened to 4×4 vehicles only until it is cleared, and traffic through the tunnel can be made one way; that happened after the 4–5 December 2026 snowfall. Rohtang Pass itself stays closed all winter. Check the road status the evening before you go."),
])
open('10914-new.html','w').write(s)

# ---------- 10945 ----------
s=open('10945-orig.html').read()
s=rep(s,'<em>Updated: October 2026 — distances, Jalori Pass, GHNP permit and trout-fishing rules re-checked.</em>',
'<em>Updated: December 2026 — best time by month, snow months and Jalori Pass winter closure added; distances and permit rules re-checked.</em>')
s=rep(s,'<p><strong>In short:</strong> go between March and June or September and November,',
'<p><strong>Best time in short:</strong> go between March and June or September and November,')
old=s[s.index('<h2>When Is the Best Time to Visit Jibhi and Tirthan Valley?</h2>'):]
old=old[:old.index('</ul>')+5]
new='''<h2>When Is the Best Time to Visit Jibhi and Tirthan Valley?</h2>
<p><strong>The best time to visit Tirthan Valley and Jibhi is March to June and September to November.</strong> Both windows have Jalori Pass open, dry trails and a clear river; October and November give the sharpest mountain views, April the rhododendrons. Come in January or February for snow, accepting that Jalori Pass will be shut, and avoid July and August, when landslides hit the Aut–Banjar road.</p>
<table>
<tbody>
<tr><th>Months</th><th>Weather and road</th><th>Good for</th><th>Watch out for</th></tr>
<tr><td>March–April</td><td>Cool days, cold nights; Jalori usually reopens in March or April</td><td>Rhododendrons on the Serolsar trail, trout season opens 1 March</td><td>Late snow can shut Jalori for a day</td></tr>
<tr><td>May–June</td><td>Warm days, pleasant evenings</td><td>Families, Ecozone walks, river picnics</td><td>Busiest and priciest weekends</td></tr>
<tr><td>July–August</td><td>Monsoon, river high</td><td>Green forests, few visitors</td><td>Landslides on Aut–Banjar and Jalori roads</td></tr>
<tr><td>September–November</td><td>Dry, clear, cold nights by November</td><td>Views from Jalori, apple harvest, autumn colour</td><td>Fishing closes 31 October</td></tr>
<tr><td>December–February</td><td>Freezing nights; snow above Shoja, light snow possible in Jibhi</td><td>Snow, quiet homestays, bonfires</td><td>Jalori Pass closed to vehicles (roughly late December–March); no fishing</td></tr>
</tbody>
</table>
<h3>When does it snow in Tirthan Valley and Jibhi?</h3>
<p>Snow is likeliest from late December to February, with the heaviest falls usually in January and February. Jalori Pass (3,120 m) and Shoja get the most; Jibhi gets snow on some days in a good winter, while Gushaini and the Tirthan river at about 1,500 m see only light, short-lived snow in most years. When Jalori is snowed in, the road can stay shut for weeks: in early 2025 the bus service over the pass was suspended for 36 days before 4×4 vehicles were let through on 9 February. If snow is the point of the trip, stay in Jibhi or Shoja rather than by the river.</p>
<h3>Is Tirthan Valley good for a New Year trip?</h3>
<p>Yes, if you want a quiet New Year: homestays in Jibhi and Gushaini run bonfire evenings, and the valley is far less crowded than Manali or Kasol. Book early, because the small cottages fill for 30 December to 1 January, carry chains or hire a 4×4 if snow is forecast on the Banjar–Jibhi road, and plan the trip without Jalori Pass and Serolsar Lake.</p>'''
s=rep(s,old,new)
s,n2=faq_add(s,[
("What is the best time to visit Tirthan Valley?","March to June and September to November. In those months Jalori Pass is open, the trails are dry and the Tirthan is clear; October and November have the clearest views, and April brings rhododendrons. December to February is good for snow and quiet stays but Jalori Pass is closed to vehicles, and July–August brings landslides on the Aut–Banjar road."),
("When does it snow in Tirthan Valley and Jibhi?","Mostly from late December to February, heaviest in January and February. Jalori Pass and Shoja get the most snow, Jibhi gets snowy days in a good winter, and Gushaini on the Tirthan river at about 1,500 m usually sees only light snow that melts quickly. For the best chance of snow, stay in Jibhi or Shoja."),
])
open('10945-new.html','w').write(s)
print(n1,n2)
for f in ['10914-new.html','10945-new.html']:
    b=open(f,'rb').read(); print(f,len(b),hashlib.sha256(b).hexdigest())
