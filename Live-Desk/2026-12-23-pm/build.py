import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Thol Lake Bird Sanctuary. Please plan my trip for <dates>")
lead = f'''<div style="border:1px solid #cfe3d6;background:#f3faf6;padding:16px 18px;border-radius:10px;margin:18px 0">
<p><strong>Plan an Ahmedabad trip with Suzu — hotel + cab + guide, costed quote in 24 h.</strong> Tell us your dates and starting city. We time the drive so you reach Thol at sunrise, then add Nal Sarovar, the old city or the Rann of Kutch. Price on request.</p>
<p><a href="{wa}" target="_blank" rel="noopener">WhatsApp +91 70874 88961</a> &nbsp; <a href="https://suzutravels.com/himachal-tour-packages-quote/?dest=Ahmedabad">Get a free quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''
GT = '<a href="https://gujarattourism.com/central-zone/ahmedabad/thol-lake-sanctuary.html" target="_blank" rel="noopener">Gujarat Tourism</a>'
faq = [
("What are the Thol Lake timings?", "Gujarat Tourism lists Thol Lake Wildlife Sanctuary as open from 6 am to 5:30 pm every day (page updated 2 November 2026), and Incredible India gives the same hours. No weekly closed day is listed. In winter the light comes up only around 7:20 am, so plan to be at the gate by about 7:30 am for the best birding."),
("What is the entry fee for Thol Lake?", "The Gujarat Forest Department collects a small entry fee at the gate, but neither Gujarat Tourism nor Incredible India prints the amount (checked 23 December 2026). We do not quote unofficial rates. Carry some cash as well as UPI, ask at the gate about camera and vehicle charges, and keep your receipt."),
("What is the best time to visit Thol Lake?", "November to February, according to Gujarat Tourism, when migratory flamingos, pelicans, ducks and geese join the resident sarus cranes. December and January are usually the peak. Ahmedabad's IMD averages for January are 27.9°C by day and 12.4°C at night with almost no rain, so mornings by the water are cold."),
("How far is Thol Lake from Ahmedabad?", "About 30 km by road from central Ahmedabad (Ashram Road), roughly 35–50 minutes depending on traffic, by OpenStreetMap routing. Gujarat Tourism's trip planner says it is only 27 km from the city. Ahmedabad Junction (Kalupur) is about 31–33 km away and the airport about 34–35 km. Gandhinagar is about 23–32 km."),
("Which birds can I see at Thol Lake?", "The Ramsar sheet records more than 320 bird species in and around the sanctuary, about 57% of Gujarat's birds, including more than 110 waterbird species. Winter brings greater flamingos, pelicans, ducks and geese; sarus cranes are present most of the year. Threatened species recorded include the white-rumped vulture, sociable lapwing and common pochard."),
("Is Thol Lake a Ramsar site?", "Yes. Thol Lake Wildlife Sanctuary is Ramsar site no. 2458, covering 699 hectares. The environment ministry announced it with three other new Indian Ramsar sites on 14 August 2021. The lake was built as an irrigation tank in 1912 under the Gaekwads of Baroda and was declared a wildlife sanctuary in 1988."),
("Can I visit Thol Lake and Nal Sarovar on the same day?", "Yes, with an early start. Do one at sunrise and the other in the late afternoon: Thol is about 30 km from Ahmedabad and Nal Sarovar about 64 km, in a different direction. Most people pick Nal Sarovar for the boat ride and Thol for the easy walk along the embankment. A private cab for the day is the practical way to do both."),
]
faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q,a in faq)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
html = f'''<p><strong>Thol Lake Bird Sanctuary, about 30 km from Ahmedabad in Mehsana district, is open 6 am to 5:30 pm every day and is best from November to February, when flamingos, pelicans and ducks join the resident sarus cranes. Arrive by 7:30 am and walk the embankment. A small gate fee is collected on the spot; official pages do not print it.</strong></p>
<p><em>Last checked: 23 December 2026</em> — timings, season, history and station distances from {GT} (page updated 2 November 2026) and Incredible India; Ramsar facts from the Ramsar Sites Information Service; weather from the India Meteorological Department (IMD) Climatological Tables 1991–2020, Ahmedabad station; road distances from OpenStreetMap routing.</p>
<div style="border:1px solid #d9c27a;background:#fffaf0;padding:16px 18px;border-radius:10px;margin:18px 0">
<h2 style="margin-top:0">Quick answer</h2>
<ul>
<li><strong>Timings:</strong> 6 am – 5:30 pm, every day (Gujarat Tourism).</li>
<li><strong>Best season:</strong> November to February; December and January are the peak.</li>
<li><strong>Best time of day:</strong> sunrise to about 10 am, and the last hour before closing.</li>
<li><strong>Entry fee:</strong> paid at the gate to the Forest Department; amount not published online — carry cash and UPI.</li>
<li><strong>Distance:</strong> about 30 km from central Ahmedabad (35–50 min); Ahmedabad Junction about 33 km.</li>
<li><strong>Status:</strong> wildlife sanctuary since 1988; Ramsar wetland no. 2458 (699 ha), announced August 2021.</li>
</ul>
</div>
{lead}
<figure><img loading="lazy" decoding="async" src="https://suzutravels.com/wp-content/uploads/2026/12/thol-lake-bird-sanctuary-gujarat.webp" alt="Greater flamingos wading and feeding in shallow water at Thol Lake, Gujarat, with a black-winged stilt and a long line of flamingos on the far shore" width="1280" height="771"><figcaption>Greater flamingos at Thol Lake. Photo: Emmanuel Dyan, <a href="https://commons.wikimedia.org/wiki/File:Thol_Lake_-_Gujarat,_India_-_Flickr_-_Emmanuel_Dyan_(12).jpg" target="_blank" rel="noopener">CC BY 2.0, via Wikimedia Commons</a></figcaption></figure>
<h2>Thol Lake timings and entry fee (2026-27)</h2>
<table>
<thead><tr><th>Item</th><th>Detail</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Visiting hours</td><td>6:00 am – 5:30 pm</td><td>{GT} (updated 2 Nov 2026); <a href="https://www.incredibleindia.gov.in/en/gujarat/ahmedabad/thol-lake-sanctuary" target="_blank" rel="noopener">Incredible India</a></td></tr>
<tr><td>Weekly closed day</td><td>None — "Every Day"</td><td>Gujarat Tourism</td></tr>
<tr><td>Entry fee (Indian, SAARC, foreign)</td><td>Collected at the gate; amount not published online</td><td>Checked 23 Dec 2026</td></tr>
<tr><td>Camera / vehicle</td><td>Ask at the gate</td><td>–</td></tr>
<tr><td>Boating</td><td>Not listed by Gujarat Tourism — Thol is seen on foot from the embankment</td><td>Gujarat Tourism</td></tr>
<tr><td>Time needed</td><td>About 1.25 hours (more for keen birders)</td><td>Gujarat Tourism trip planner</td></tr>
<tr><td>Managed by</td><td>Forest and Irrigation departments, Government of Gujarat</td><td>Gujarat Tourism</td></tr>
</tbody>
</table>
<p><small>We do not print fee figures from unofficial websites: they are often old. If you need the exact amount before you travel, ask us on WhatsApp and we will check with the local office.</small></p>
<h2>Best time to visit within the day</h2>
<ul>
<li><strong>Gate opening to 10 am (best):</strong> birds are feeding close to the edges, the wind is light and the morning sun is behind you on the embankment. In December–January sunrise is around 7:15–7:20 am.</li>
<li><strong>10 am – 3 pm:</strong> glare on the water and flocks resting far out. A good time for a long lunch in Ahmedabad or Gandhinagar.</li>
<li><strong>4 – 5:30 pm:</strong> a second good window as birds move to roost; gates close at 5:30 pm, before sunset in winter.</li>
<li><strong>Weekends and the Uttarayan kite days in mid-January</strong> bring the most visitors. A weekday morning is quieter.</li>
</ul>
<h2>Thol Lake month by month</h2>
<table>
<thead><tr><th>Month</th><th>Ahmedabad day / night (°C)</th><th>Rain (mm)</th><th>Birds and water</th></tr></thead>
<tbody>
<tr><td>November</td><td>33.1 / 17.2</td><td>1.9</td><td>Migrants arriving; lake full after the monsoon</td></tr>
<tr><td><strong>December</strong></td><td>29.5 / 13.6</td><td>0.9</td><td><strong>Peak: flamingos, pelicans, ducks, geese</strong></td></tr>
<tr><td><strong>January</strong></td><td>27.9 / 12.4</td><td>1.2</td><td><strong>Peak; coldest mornings</strong></td></tr>
<tr><td>February</td><td>31.0 / 14.6</td><td>0.6</td><td>Still good; numbers fall towards March</td></tr>
<tr><td>March</td><td>35.8 / 19.6</td><td>1.1</td><td>Most migrants gone; resident birds and sarus cranes</td></tr>
<tr><td>April – June</td><td>39.7 – 41.8 / 24.2 – 27.7</td><td>2.5 – 84</td><td>Very hot; visit only at opening time</td></tr>
<tr><td>July – October</td><td>Monsoon, then warm</td><td>High in Jul–Aug</td><td>Gujarat Tourism's trip planner calls it good for waterfowl in the monsoon too</td></tr>
</tbody>
</table>
<p><small>Temperatures and rain are IMD 1991–2020 averages for Ahmedabad, about 30 km from the lake; mornings in the open feel colder. Season from {GT}.</small></p>
<h2>What you will see</h2>
<p>Thol is a shallow reservoir of about 7 sq km of open water, marsh and scrub. It was built in 1912 as an irrigation tank under the Gaekwads of Baroda, and farmers still use its water. It became a wildlife sanctuary in 1988. The <a href="https://rsis.ramsar.org/ris/2458" target="_blank" rel="noopener">Ramsar Information Service</a> lists it as site no. 2458 (699 ha), on the Central Asian Flyway, with more than 320 bird species and more than 110 waterbird species, about 43% of India's waterbirds. Gujarat Tourism's own page gives a lower figure, "over 160 species", for the birds commonly seen.</p>
<ul>
<li><strong>Winter visitors:</strong> greater flamingos, great white pelicans, ducks, geese and many waders.</li>
<li><strong>All year:</strong> sarus cranes, the world's tallest flying bird, often in pairs in the fields and marsh around the lake.</li>
<li><strong>Threatened species recorded:</strong> white-rumped vulture and sociable lapwing (critically endangered), sarus crane, common pochard and lesser white-fronted goose (vulnerable), as announced by the <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=1745671" target="_blank" rel="noopener">environment ministry (PIB, 14 Aug 2021)</a>.</li>
<li><strong>Around the lake:</strong> blackbuck, jackals and nilgai (blue bull) in the surrounding fields.</li>
</ul>
<p>Binoculars help more than a big lens, because many flocks stay in the middle of the lake. Walk slowly, keep your voice down and stay on the path, as the Gujarat Forest Department's visitor rules ask.</p>
<h2>How to reach Thol Lake</h2>
<table>
<thead><tr><th>From</th><th>Distance by road</th><th>Time</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Ahmedabad (Ashram Road)</td><td>about 30 km</td><td>35 – 50 min</td><td>Leave by 6:45 am for a sunrise start</td></tr>
<tr><td>Ahmedabad Junction (Kalupur)</td><td>about 33 km</td><td>40 min – 1.2 h</td><td>Main station for trains from Delhi and Mumbai; Gujarat Tourism gives 31.3 km</td></tr>
<tr><td>Ahmedabad airport (AMD)</td><td>about 35 km</td><td>45 – 55 min</td><td>Nearest airport; Gujarat Tourism gives 34.1 km</td></tr>
<tr><td>Gandhinagar</td><td>about 23 – 32 km</td><td>35 – 45 min</td><td>Gujarat Tourism gives 23 km; our route from the city centre is about 32 km</td></tr>
<tr><td><a href="https://suzutravels.com/nal-sarovar-bird-sanctuary/">Nal Sarovar</a></td><td>about 68 km</td><td>1.25 – 1.5 h</td><td>The other big winter wetland near Ahmedabad</td></tr>
</tbody>
</table>
<p>There is no metro or railway to the lake. Ahmedabad Metro helps only inside the city. A private cab for the morning is the easiest option; buses run to nearby villages but not at sunrise.</p>
<h2>Tips for a good visit</h2>
<ul>
<li>Wear layers in December and January: the IMD average night low in Ahmedabad is about 12–14°C.</li>
<li>Carry water, a cap and sunscreen; there is little shade along the embankment.</li>
<li>Smoking, loud music, feeding birds and plastic are not allowed in sanctuaries; take your rubbish back.</li>
<li>Wear dull colours — khaki, brown or olive — as the Forest Department suggests.</li>
<li>Uttarayan, Gujarat's kite festival, falls with Makar Sankranti in mid-January — see our <a href="https://suzutravels.com/makar-sankranti-2027/">Makar Sankranti 2027 guide</a>; Ahmedabad hotels fill early.</li>
</ul>
<h2>Plan a Gujarat winter around it</h2>
<p>Thol fits a morning from Ahmedabad. Add the heritage city from our <a href="https://suzutravels.com/places-to-visit-in-ahmedabad/">places to visit in Ahmedabad</a> list, the boat ride at <a href="https://suzutravels.com/nal-sarovar-bird-sanctuary/">Nal Sarovar</a>, the white desert during <a href="https://suzutravels.com/rann-utsav/">Rann Utsav</a>, or go south to the <a href="https://suzutravels.com/statue-of-unity-tickets/">Statue of Unity</a> and the lions of <a href="https://suzutravels.com/gir-safari-booking/">Gir</a>.</p>
<h2>Thol Lake — FAQ</h2>
{faq_html}
{lead}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
open("thol.html","w").write(html)
import re
txt=re.sub('<[^>]+>',' ',html.split('<script')[0]); print(len(txt.split()),'words')
for q,a in faq: print(len(a.split()), q)
