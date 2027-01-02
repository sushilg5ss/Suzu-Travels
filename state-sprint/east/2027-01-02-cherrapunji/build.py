import json, urllib.parse, hashlib
wa_text = "Hi Suzu Travels, I read your guide on Cherrapunji (Sohra). Please plan my trip for <dates>"
WA = "https://wa.me/917087488961?text=" + urllib.parse.quote(wa_text)
Q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Cherrapunji"

def cta(h):
    return f'''<div style="padding:18px;border:1px solid #d9c27a;border-radius:10px;background:#fffaf0;margin:22px 0">
<p><strong>{h}</strong> Tell us your dates, how many people and where you start (Guwahati or Shillong). We send a day-wise costed plan with stay and car, price on request — costed quote in 24 hours.</p>
<p><a href="{WA}">WhatsApp us</a> <a href="{Q}">Get a free quote</a> <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''

faqs = [
("How far is Cherrapunji from Shillong?",
 "Meghalaya Tourism gives 54 km on State Highway 5, and its older Sohra Circuit page says 56 km. From Police Bazar our route check came to about 51 km. Plan about 1.5 hours one way by car, longer in fog or if you stop at Mawkdok and the viewpoints on the way, which most people do."),
("Is Cherrapunji worth visiting in winter?",
 "Yes, if you want clear views. December to February is the driest part of the year, so the gorges, the Bangladesh plains and the caves are easy to see and walk. The trade-off is water: Nohkalikai and Seven Sisters Falls run thin in the dry season. Come in the monsoon for full waterfalls, with more cloud and slippery paths."),
("What are the timings of Nohkalikai Falls?",
 "Meghalaya Tourism lists Nohkalikai Falls as open from 8:00 am to 5:00 pm daily (checked Jan 2027). Arwah Cave is also listed 8 am to 5 pm. Go early in the day: cloud often rolls into the gorge by afternoon and can hide the fall completely. Some spots may charge a small local entry or parking fee, so carry cash."),
("How many days are enough for Cherrapunji?",
 "One full day from Shillong covers Mawkdok, Nohkalikai, Mawsmai Cave, Seven Sisters Falls and the Eco Park. Stay two nights in or near Sohra if you want the Nongriat double-decker root bridge, a long, steep stone staircase down and back that takes most of a day. Three nights lets you add Dainthlen and Wei Saw Dong without rushing."),
("Is Cherrapunji the wettest place on Earth?",
 "Not any more. Nearby Mawsynram now has the higher long-term average. Sohra still holds the records for the most rain in a calendar month, about 9,300 mm in July 1861, and in a twelve-month period, August 1860 to July 1861. Its average is close to 11,800 mm a year, with most of it between May and September."),
("How do I reach Cherrapunji from Guwahati?",
 "Guwahati airport is about 165 to 168 km from Sohra and Guwahati railway station about 145 km. Drive up to Shillong on the national highway and continue 54 km on SH5. Plan 4 to 5 hours by car. Shared taxis run Guwahati–Shillong and Shillong–Sohra daily, but a private car is easier if you want to stop at the falls."),
("Do I need a permit for Cherrapunji?",
 "No permit is needed for Indian travellers to visit Sohra or the rest of Meghalaya. Foreign nationals also do not need a special permit for Meghalaya. Carry a photo ID for hotel check-in. A local guide is advised by Meghalaya Tourism for caves and longer walks but is not compulsory for the main viewpoints."),
]

faq_html = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q,a in faqs)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

climate = [("Jan",7.2,15.7,11),("Feb",8.9,17.3,46),("Mar",12.5,20.5,240),("Apr",14.5,21.7,938),("May",16.1,22.4,1214),("Jun",17.9,22.7,2294),("Jul",18.1,22.0,3272),("Aug",18.2,22.9,1760),("Sep",17.5,22.7,1352),("Oct",15.8,22.7,549),("Nov",12.3,20.4,72),("Dec",8.3,17.0,29)]
notes = {"Jan":"Dry, clear, cold nights","Feb":"Dry, views good","Mar":"First showers","Apr":"Pre-monsoon storms","May":"Monsoon starts","Jun":"Very wet, falls full","Jul":"Wettest month","Aug":"Very wet","Sep":"Wet, falls full","Oct":"Clearing, falls still good","Nov":"Dry, clear","Dec":"Dry, thin falls"}
crow = "".join(f"<tr><td>{m}</td><td>{lo}°C</td><td>{hi}°C</td><td>{p:,} mm</td><td>{notes[m]}</td></tr>" for m,lo,hi,p in climate)

html = f'''<p><strong>Cherrapunji (official name Sohra) is a plateau town 54 km south of Shillong in Meghalaya's East Khasi Hills, at about 1,430 m. It is best known for Nohkalikai Falls, Seven Sisters Falls, Mawsmai and Arwah caves and the Nongriat double-decker root bridge. One full day from Shillong covers the main sights; two nights are needed for the root bridge walk.</strong></p>

<div style="padding:16px;border:1px solid #cfe3d8;border-radius:10px;background:#f4faf6;margin:18px 0">
<p><strong>Quick answer</strong></p>
<ul>
<li><strong>Where:</strong> Sohra, East Khasi Hills, Meghalaya — 54 km from Shillong on SH5, about 165 km from Guwahati airport.</li>
<li><strong>Must see:</strong> Nohkalikai Falls (8 am–5 pm), Seven Sisters Falls, Mawsmai Cave (lit, about 150 m), Arwah Cave, Eco Park, Mawkdok valley viewpoint.</li>
<li><strong>Best time:</strong> October–November for water plus clear views; December–February for dry, clear weather (thin falls); June–September for full waterfalls and heavy rain.</li>
<li><strong>Days:</strong> 1 day from Shillong; 2 nights if you walk to the Nongriat double-decker root bridge.</li>
<li><strong>Cost:</strong> price on request — costed quote in 24 hours.</li>
</ul>
<p style="font-size:13px">Facts checked Jan 2027 from Meghalaya Tourism, the Department of Tourism's Sohra Circuit page and Incredible India. Distances from those pages; our own route check is marked.</p>
</div>

{cta("Planning Cherrapunji?")}

<h2>Cherrapunji or Sohra: what the name means</h2>
<p>Sohra is the original Khasi name. British officials wrote it as "Cherra", and "punji" was added later, so most Indian travellers still search for Cherrapunji. Signboards, the government and the district now use Sohra, so look for both names on maps and buses. The Department of Tourism notes Sohra was made the capital of Assam in 1832; it moved to Shillong in 1866.</p>
<p>The town sits on the edge of the Shillong plateau facing Bangladesh. That edge is why it gets so much rain and why the views are so big: the cliffs drop hundreds of metres to the plains, and the waterfalls pour straight off them.</p>

<h2>12 places to visit in Cherrapunji</h2>
<table>
<thead><tr><th>#</th><th>Place</th><th>What it is</th><th>Distance / note</th></tr></thead>
<tbody>
<tr><td>1</td><td>Nohkalikai Falls</td><td>Plunge waterfall, about 340 m, into a green pool</td><td>7.5 km from Sohra; open 8 am–5 pm daily</td></tr>
<tr><td>2</td><td>Seven Sisters Falls (Nohsngithiang)</td><td>Seven-part fall, drop of more than 300 m, off limestone cliffs</td><td>About 1 km south of Mawsmai village; best at sunset</td></tr>
<tr><td>3</td><td>Mawsmai Cave</td><td>Limestone cave, about 150 m inside, lit for visitors</td><td>About 6 km south of Sohra market</td></tr>
<tr><td>4</td><td>Arwah Cave</td><td>Limestone cave reached by a forest path</td><td>Near Sohra town; listed 8 am–5 pm</td></tr>
<tr><td>5</td><td>Eco Park</td><td>Government park on the plateau edge, orchid greenhouse, views to the Sylhet plains</td><td>Good view of the canyons and falls</td></tr>
<tr><td>6</td><td>Mawkdok (Dympep) valley viewpoint</td><td>Forest Department viewpoint at the Duwan Singh Syiem Bridge</td><td>On the Shillong–Sohra road, a few km from Umtyngar</td></tr>
<tr><td>7</td><td>Dainthlen Falls</td><td>Falls over flat rock, tied to the Thlen snake legend</td><td>5 km off the road just before Sohra</td></tr>
<tr><td>8</td><td>Wei Saw Dong</td><td>Three-tiered waterfall</td><td>Walk down from the road; slippery when wet</td></tr>
<tr><td>9</td><td>Nongriat double-decker root bridge</td><td>Two living root bridges, one above the other</td><td>Walk from Tyrna, about 7 km from Sohra; full day</td></tr>
<tr><td>10</td><td>Khoh Ramhah (Motrop)</td><td>Giant cone-shaped rock, picnic spot</td><td>On the way to Seven Sisters Falls</td></tr>
<tr><td>11</td><td>Thangkharang Park</td><td>Forest Department park over Kynrem Falls and the Bangladesh plains</td><td>About 8 km from Sohra on the Mawsmai–Shella road</td></tr>
<tr><td>12</td><td>Nongsawlia</td><td>Site of the first Welsh mission and church in the Khasi Hills</td><td>About 2 km south of Sohra</td></tr>
</tbody>
</table>
<p style="font-size:13px">Heights, lengths and distances: Meghalaya Tourism and the Sohra Circuit page (checked Jan 2027). Tyrna distance: our route check.</p>

<h3>Nohkalikai Falls</h3>
<p>The star of Sohra. Meghalaya Tourism describes it plunging about 340 metres into a deep emerald pool, one of the tallest plunge waterfalls in India. The falls are fed only by rain collected on a small plateau, so they are strongest from the monsoon to about November and thin from December to February. Morning is best: cloud fills the gorge most afternoons. The viewing area has steps down to a lower viewpoint; the walk to the pool below is a separate, steep half-day trek with a local guide.</p>

<h3>Seven Sisters Falls (Nohsngithiang)</h3>
<p>Seven streams fall side by side off the limestone cliff near Mawsmai. In the monsoon the segments spread along most of the cliff; in winter you may see only one or two. Meghalaya Tourism suggests staying until sunset, when the light turns the falls gold. On a clear day you look straight out over the Bangladesh plains.</p>

<h3>Mawsmai and Arwah caves</h3>
<p>Mawsmai is the easy one: about 150 metres of limestone passage, lit, with narrow squeezes and low roofs. Wear shoes that grip on wet rock and expect to bend double in places. Arwah Cave is reached by a forest path; carry a torch and limit flash photography. Both are short visits, about 45 minutes each.</p>

<h3>Nongriat double-decker root bridge</h3>
<p>The most famous living root bridge in Meghalaya is a walk, not a drive. From Tyrna village near Sohra it is a long stone staircase down into the valley and back up the same way. Fit walkers do it in a day; give it a night in Nongriat if you are slow on steps. Our <a href="https://suzutravels.com/living-root-bridges/">living root bridges guide</a> compares the easy and hard bridges and what each walk involves.</p>

<h2>Cherrapunji weather by month</h2>
<p>Sohra averages close to 11,800 mm of rain a year, almost all of it from April to October. November to February is dry and clear. Figures below are long-term monthly normals (WMO station 42515, via NOAA).</p>
<table>
<thead><tr><th>Month</th><th>Avg low</th><th>Avg high</th><th>Rain</th><th>What to expect</th></tr></thead>
<tbody>{crow}</tbody>
</table>
<p><strong>Honest note:</strong> January nights at 1,430 m drop to about 7°C, and wind on the cliff edge makes it feel colder. Bring a warm jacket even if Guwahati was mild. In the monsoon, landslides can close the Sohra road for hours; keep a spare half-day.</p>
<p>For the whole state month by month, see <a href="https://suzutravels.com/best-time-to-visit-meghalaya/">best time to visit Meghalaya</a>.</p>

<h2>One-day Cherrapunji plan from Shillong</h2>
<table>
<thead><tr><th>Time</th><th>Stop</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>7:00 am</td><td>Leave Shillong</td><td>Early start beats the afternoon cloud</td></tr>
<tr><td>7:45 am</td><td>Mawkdok valley viewpoint</td><td>20 minutes; tea stalls on the road</td></tr>
<tr><td>9:00 am</td><td>Nohkalikai Falls</td><td>1 hour; best light and clearest gorge</td></tr>
<tr><td>10:30 am</td><td>Mawsmai Cave</td><td>45 minutes; wear grippy shoes</td></tr>
<tr><td>11:30 am</td><td>Seven Sisters Falls and Khoh Ramhah</td><td>45 minutes</td></tr>
<tr><td>1:00 pm</td><td>Lunch in Sohra</td><td>Khasi rice and pork or veg thali</td></tr>
<tr><td>2:00 pm</td><td>Eco Park</td><td>45 minutes; views to the plains</td></tr>
<tr><td>3:00 pm</td><td>Arwah Cave or Dainthlen Falls</td><td>Pick one</td></tr>
<tr><td>4:30 pm</td><td>Drive back</td><td>In Shillong by about 6 pm; dark by 5 pm in winter</td></tr>
</tbody>
</table>
<p>With two nights, spend day two on the Nongriat root bridge walk and day three at Wei Saw Dong and Thangkharang Park before driving on to <a href="https://suzutravels.com/dawki-river/">Dawki</a> or <a href="https://suzutravels.com/mawlynnong-village/">Mawlynnong</a>.</p>

<h2>How to reach Cherrapunji</h2>
<table>
<thead><tr><th>From</th><th>Distance</th><th>Plan for</th></tr></thead>
<tbody>
<tr><td>Shillong</td><td>54–56 km (SH5)</td><td>About 1.5 hours by car</td></tr>
<tr><td>Shillong airport (Umroi)</td><td>About 80 km</td><td>About 2 hours</td></tr>
<tr><td>Guwahati airport</td><td>About 165–168 km</td><td>4 to 5 hours</td></tr>
<tr><td>Guwahati railway station</td><td>About 145 km</td><td>4 to 4.5 hours</td></tr>
<tr><td>Dawki</td><td>About 86 km (our route check)</td><td>About 2.5 hours</td></tr>
</tbody>
</table>
<p>There is no railway to Shillong or Sohra; Guwahati is the nearest station. Public buses are limited, but shared Sumos and taxis run Shillong–Sohra every day (Meghalaya Tourism). They do not stop at the falls. For sightseeing, hire a car for the day from Shillong or stay in Sohra. Read our <a href="https://suzutravels.com/guwahati-to-shillong/">Guwahati to Shillong guide</a> for taxis, shared cabs and buses on the first leg.</p>

<h2>Where to stay</h2>
<p>Most travellers stay in Shillong and do Sohra as a day trip. Staying in Sohra itself gives you the early morning views and makes the root bridge walk easy. There are homestays in Sohra, Laitkynsew and Nongriat village (simple rooms, shared bathrooms in Nongriat), and a few resorts on the plateau edge. Book ahead for Christmas, New Year and long weekends.</p>

<h2>Tips before you go</h2>
<ul>
<li>Start early. Cloud often hides Nohkalikai and Seven Sisters by early afternoon.</li>
<li>Carry cash for small local fees, parking and food.</li>
<li>Wear shoes with grip. Cave floors, steps and rock near the falls are wet most of the year.</li>
<li>Keep away from cliff edges without railings, especially in fog and wind.</li>
<li>Carry an umbrella or rain jacket in every month except December to February.</li>
<li>Pack your trash out; the Khasi Hills villages take cleanliness seriously.</li>
</ul>
<p>Building a longer trip? Our <a href="https://suzutravels.com/places-to-visit-in-meghalaya/">places to visit in Meghalaya</a> guide has a 5-day plan with Shillong, Sohra, Dawki and Mawlynnong, and <a href="https://suzutravels.com/places-to-visit-in-shillong/">places to visit in Shillong</a> covers your base town.</p>

{cta("Want a Cherrapunji and Meghalaya trip planned for you?")}

<h2>Cherrapunji FAQs</h2>
{faq_html}
<p style="font-size:13px">Sources (checked Jan 2027): Meghalaya Tourism pages for Sohra, Nohkalikai, Nohsngithiang and Mawsmai Cave; Department of Tourism, Government of Meghalaya, Sohra Circuit; Incredible India (Arwah Cave); Wikipedia (Cherrapunji, rainfall records, NOAA normals). Suzu Travels is an HP Tourism registered travel agent, <a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>.</p>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
open("post.html","w").write(html)
import re
words = len(re.sub(r"<[^>]+>"," ",html.split('<script')[0]).split())
print("words",words, "bytes",len(html.encode()), hashlib.sha256(html.encode()).hexdigest())
for b in ["24/7","24x7","guaranteed","most trusted","No.1","verified","vetted"]:
    if b.lower() in html.lower(): print("BANNED",b)
