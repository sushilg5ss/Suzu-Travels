import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Nal Sarovar Bird Sanctuary. Please plan my trip for <dates>")
q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Ahmedabad"
lead = f'''<div style="border:1px solid #cfe3d6;background:#f3faf6;padding:16px 18px;border-radius:10px;margin:18px 0">
<p><strong>Plan an Ahmedabad trip with Suzu — hotel + cab + guide, costed quote in 24 h.</strong> Tell us your dates and starting city. We time the drive so you reach Nal Sarovar for the early-morning birds, then add the old city, Thol Lake or the Rann of Kutch. Price on request.</p>
<p><a href="{wa}">WhatsApp +91 70874 88961</a> &nbsp; <a href="{q}">Get a free quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''
faqs = [
("What are the Nal Sarovar Bird Sanctuary timings?",
 "Gujarat Tourism lists the visiting hours as 6 am to 6 pm (page updated 2 November 2026). Gates and boats depend on daylight, so the useful window in winter is roughly sunrise, about 7:20 am in January, to sunset, about 6:15 pm. Reach by 7:30 am: birds are most active at daybreak and the light is best."),
("What is the entry fee for Nal Sarovar?",
 "The fee is collected at the gate by the Gujarat Forest Department, and the official Gujarat Tourism page does not print the amount. Travel guides list about ₹75 per adult on weekdays, ₹85 on weekends and ₹200 for a camera. Treat these as indicative, carry cash and UPI, and keep the gate receipt for the boat counter."),
("What is the best time to visit Nal Sarovar?",
 "November to February, according to Gujarat Tourism, with December and January usually the busiest months for migratory ducks, geese, pelicans and flamingos. Go on a weekday morning. Ahmedabad's IMD averages for January are 27.9°C by day and 12.4°C at night with almost no rain, so mornings on the lake are cold."),
("How far is Nal Sarovar from Ahmedabad?",
 "About 64 km by road from central Ahmedabad (Ashram Road), around one hour in light traffic and 1.5 hours on a normal morning. Gujarat Tourism describes it as about 60 km south-west of the city, roughly an hour's drive. The nearest railway station is Viramgam, about 40 km away by road."),
("Is boating compulsory at Nal Sarovar?",
 "No, but most birds stay out on the open water and around the islands, so a boat ride is the main way to see them. Boats are hand-poled local boats, and a shared seat or a whole boat can be hired near the jetty. Travel guides list about ₹220 a seat; confirm the rate and the route length before you board."),
("Is Nal Sarovar a Ramsar site?",
 "Yes. Nalsarovar was designated a Ramsar wetland of international importance on 24 September 2012 (site no. 2078, 12,000 ha). The Ramsar sheet records 210 bird species, with an average of about 1.74 lakh birds counted in winter, and globally threatened species such as the Sociable Lapwing and Marbled Teal on migration."),
("Can I visit Nal Sarovar and Thol Lake on the same day?",
 "Yes. Both lie west of Ahmedabad and both are bird sanctuaries. Do Nal Sarovar at sunrise because it is larger and has boats, then stop at Thol Lake on the way back for herons, cranes and ducks along its embankment. Start before 6 am from Ahmedabad and you are back by mid-afternoon."),
]
faq_html = "\n".join(f"<h3>{q_}</h3>\n<p>{a}</p>" for q_, a in faqs)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q_,"acceptedAnswer":{"@type":"Answer","text":a}} for q_,a in faqs]}
body = f'''<p><strong>Nal Sarovar (Nalsarovar) Bird Sanctuary, about 64 km west of Ahmedabad, is open 6 am to 6 pm and is at its best from November to February, when migratory ducks, pelicans and flamingos crowd the lake. Arrive by 7:30 am and take a boat. The gate fee is paid on the spot; the official tourism page does not print it.</strong></p>

<p><em>Last checked: 21 December 2026</em> — timings, season and rail station from Gujarat Tourism (page updated 2 November 2026); Ramsar facts from the Ramsar Sites Information Service; weather from the India Meteorological Department (IMD) Climatological Tables 1991–2020, Ahmedabad station; road distances from OpenStreetMap routing.</p>

<div style="border:1px solid #d9c27a;background:#fffaf0;padding:16px 18px;border-radius:10px;margin:18px 0">
<h2 style="margin-top:0">Quick answer</h2>
<ul>
<li><strong>Timings:</strong> 6 am – 6 pm (Gujarat Tourism). No weekly closed day is listed.</li>
<li><strong>Best season:</strong> November to February; December and January are peak.</li>
<li><strong>Best time of day:</strong> sunrise to about 10 am, and the last hour before sunset.</li>
<li><strong>Entry fee:</strong> paid at the gate to the Forest Department; guides list about ₹75 (weekdays) / ₹85 (weekends) per adult and ₹200 per camera — confirm at the gate.</li>
<li><strong>Boat ride:</strong> the main way to see the birds; guides list about ₹220 a seat.</li>
<li><strong>Distance:</strong> about 64 km from Ahmedabad (1–1.5 h); nearest railway station Viramgam, about 40 km.</li>
<li><strong>Status:</strong> Ramsar wetland since 24 September 2012; wildlife sanctuary since 1969.</li>
</ul>
</div>

{lead}

<figure><img src="https://suzutravels.com/wp-content/uploads/2026/12/nal-sarovar-migratory-birds-flock-sky.webp" alt="Long V-shaped lines of migratory birds flying across a pink and blue winter dawn sky over Nal Sarovar, Gujarat" width="1024" height="566" loading="lazy"><figcaption>Migratory birds over Nal Sarovar at dawn, February. Photo: Ramesh Gadhvi, <a href="https://commons.wikimedia.org/wiki/File:Sky_over_the_Ramsar_Site_Nal_Sarovar_at_Gujarat,_India.jpg" target="_blank" rel="noopener">CC BY-SA 4.0, via Wikimedia Commons</a></figcaption></figure>

<h2>Nal Sarovar timings and entry fee (2026-27)</h2>
<table>
<thead><tr><th>Item</th><th>Detail</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Visiting hours</td><td>6:00 am – 6:00 pm</td><td><a href="https://gujarattourism.com/central-zone/ahmedabad/nalsarovar-bird-sanctuary.html" target="_blank" rel="noopener">Gujarat Tourism</a> (updated 2 Nov 2026)</td></tr>
<tr><td>Weekly closed day</td><td>None listed</td><td>Gujarat Tourism</td></tr>
<tr><td>Entry fee (adult, Indian)</td><td>About ₹75 weekdays, ₹85 weekends and holidays*</td><td><a href="https://www.trawell.in/gujarat/ahmedabad/nalsarovar-bird-sanctuary" target="_blank" rel="noopener">Trawell guide</a></td></tr>
<tr><td>Camera</td><td>About ₹200*</td><td>Trawell guide</td></tr>
<tr><td>Boat (shared seat)</td><td>About ₹220 per person*</td><td>Trawell guide</td></tr>
<tr><td>Boat (whole boat)</td><td>About ₹1,320*</td><td>Trawell guide</td></tr>
<tr><td>Foreign nationals, children, vehicles</td><td>Not published online — ask at the gate</td><td>–</td></tr>
</tbody>
</table>
<p><small>*The Gujarat Forest Department collects the fees at the gate, and neither the Gujarat Tourism page nor its trip planner prints amounts (checked 21 December 2026). The rates above are from a travel guide, not an official list, and may have changed. Carry cash as well as UPI, and keep your entry receipt for the boat counter.</small></p>

<h2>Best time to visit within the day</h2>
<ul>
<li><strong>6:30 – 10:00 am (best):</strong> Gujarat Tourism notes that ducks, geese, eagles, spoonbills, cranes, pelicans and flamingos are best seen at daybreak and dusk. Wind is usually light, and the low sun lights the birds from behind you.</li>
<li><strong>10 am – 3 pm:</strong> the lake glares, birds rest far out and weekend boats queue. Use this time for the interpretation centre and lunch.</li>
<li><strong>4 – 6 pm:</strong> a second good window as flocks move to roost, but the boats stop with the light, so start your ride by about 4:30 pm.</li>
<li><strong>Weekends and the Uttarayan kite-festival days in mid-January:</strong> the heaviest crowds of the season. A weekday morning is far quieter.</li>
</ul>

<h2>Nal Sarovar month by month</h2>
<table>
<thead><tr><th>Month</th><th>Ahmedabad day / night (°C)</th><th>Rain (mm)</th><th>Birds and water</th></tr></thead>
<tbody>
<tr><td>November</td><td>33.1 / 17.2</td><td>1.9</td><td>Migrants arriving; water still high after the monsoon</td></tr>
<tr><td><strong>December</strong></td><td>29.5 / 13.6</td><td>0.9</td><td><strong>Peak: ducks, geese, pelicans, flamingos</strong></td></tr>
<tr><td><strong>January</strong></td><td>27.9 / 12.4</td><td>1.2</td><td><strong>Peak; coldest, crispest mornings</strong></td></tr>
<tr><td>February</td><td>31.0 / 14.6</td><td>0.6</td><td>Still good; numbers start to fall late in the month</td></tr>
<tr><td>March</td><td>35.8 / 19.6</td><td>1.1</td><td>Most migrants leave; resident birds only</td></tr>
<tr><td>April – June</td><td>39.7 – 41.8 / 24.2 – 27.7</td><td>2.5 – 84</td><td>Hot; lake shrinks and boating can be limited</td></tr>
</tbody>
</table>
<p><small>Temperatures and rain are IMD 1991–2020 averages for Ahmedabad, about 60 km east of the lake; mornings on the open water feel colder. The Ramsar sheet notes that the lake's depth and salinity vary with each year's rainfall, so bird numbers also change from year to year. Months from <a href="https://gujarattourism.com/central-zone/ahmedabad/nalsarovar-bird-sanctuary.html" target="_blank" rel="noopener">Gujarat Tourism</a>.</small></p>

<h2>What you will see</h2>
<p>Nal Sarovar is a shallow natural lake of about 120 sq km dotted with small islands. The <a href="https://rsis.ramsar.org/ris/2078" target="_blank" rel="noopener">Ramsar Information Service</a> describes it as the largest natural wetland of the Thar Desert biogeographic region and an important stop on the Central Asian Flyway. It records 210 bird species, with an average of 174,128 birds counted in winter and about 50,000 in summer.</p>
<ul>
<li><strong>Common winter birds:</strong> greater and lesser flamingos, rosy and Dalmatian pelicans, ducks and geese, spoonbills, herons, storks and cranes.</li>
<li><strong>Rare visitors:</strong> the critically endangered Sociable Lapwing and the vulnerable Marbled Teal on migration (Ramsar sheet).</li>
<li><strong>In the dry season:</strong> sarus cranes, and sometimes Indian wild ass at the edges.</li>
</ul>
<p>Binoculars matter more than a big lens. Hire a local boatman who knows where the flocks are that week, and ask him to keep a respectful distance from resting birds.</p>

<h2>How to reach Nal Sarovar</h2>
<table>
<thead><tr><th>From</th><th>Distance by road</th><th>Time</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Ahmedabad (Ashram Road)</td><td>about 64 km</td><td>1 – 1.5 h</td><td>Via Sanand; leave by 6 am for sunrise</td></tr>
<tr><td>Viramgam railway station</td><td>about 40 km</td><td>about 45 min</td><td>Nearest station (Gujarat Tourism); taxis are limited, book ahead</td></tr>
<tr><td>Ahmedabad Junction (Kalupur)</td><td>about 67 km</td><td>1 – 1.5 h</td><td>Main long-distance station; most trains from Delhi and Mumbai</td></tr>
<tr><td>Ahmedabad airport (AMD)</td><td>about 76 km</td><td>1.25 – 2 h</td><td>Nearest airport</td></tr>
</tbody>
</table>
<p>There is no metro to the lake. Ahmedabad Metro helps only inside the city, so the practical options are a private cab for the day or a self-drive car. Local buses do run towards the Nalsarovar area, but not on a schedule that suits a sunrise visit.</p>

<h2>Tips for a good visit</h2>
<ul>
<li>Wear layers: January mornings on the water are around 12–15°C with wind.</li>
<li>Carry water, a cap and sunscreen; there is little shade on the boats.</li>
<li>Take all plastic back with you. The sanctuary is a protected wetland.</li>
<li>Combine it with <strong>Thol Lake</strong>, a smaller bird sanctuary nearer Ahmedabad, on the way back.</li>
<li>Uttarayan, Gujarat's kite festival, comes with Makar Sankranti in mid-January (Sankranti is on Friday 15 January 2027) — Ahmedabad hotels fill early; see our <a href="https://suzutravels.com/makar-sankranti-2027/">Makar Sankranti 2027 guide</a>.</li>
</ul>

<h2>Plan a Gujarat winter around it</h2>
<p>Nal Sarovar fits a half day from Ahmedabad. Pair it with the city's heritage sights from our <a href="https://suzutravels.com/places-to-visit-in-ahmedabad/">places to visit in Ahmedabad</a> list, then go west to the white desert during <a href="https://suzutravels.com/rann-utsav/">Rann Utsav</a> (check the <a href="https://suzutravels.com/rann-of-kutch-weather/">Rann of Kutch weather</a> first) or south to the <a href="https://suzutravels.com/statue-of-unity-tickets/">Statue of Unity</a> and the lions of <a href="https://suzutravels.com/gir-safari-booking/">Gir</a>.</p>

<h2>Nal Sarovar — FAQ</h2>
{faq_html}

{lead}

<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
open("nal-sarovar.html","w").write(body)
print(len(body.split()), "words")
