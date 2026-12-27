import json, html, hashlib, pathlib

WA = "https://wa.me/917087488961?text=Hi%20Suzu%20Travels%2C%20I%20read%20your%20guide%20on%20Little%20Rann%20of%20Kutch.%20Please%20plan%20my%20trip%20for%20%3Cdates%3E"
QUOTE = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Little%20Rann%20of%20Kutch"
GT = "https://gujarattourism.com/saurashtra/surendranagar/wild-ass-sanctuary-in-little-rann-of-kutch.html"
CENSUS = "https://deshgujarat.com/2024/10/07/gujarats-wild-ass-population-grows-by-26-in-5-years-reaching-7672/"
WIKI = "https://en.wikipedia.org/wiki/Indian_Wild_Ass_Sanctuary"
CLOSE = "https://deshgujarat.com/2025/06/12/all-sanctuaries-national-parks-in-gujarat-to-remain-shut-for-tourists-during-monsoon/"
RULES = "https://forests.gujarat.gov.in/dos-and-donts.htm"

lead = f"""<div style="border:1px solid #cfe3d6;background:#f3faf6;padding:16px 18px;border-radius:10px;margin:18px 0">
<p><strong>Plan a Little Rann of Kutch trip with Suzu — hotel + cab + guide, costed quote in 24 h.</strong> Tell us your dates and starting city. We book a stay near Dasada, time the jeep safari for sunrise or sunset, and can add Nal Sarovar, Ahmedabad or the White Rann. Price on request.</p>
<p><a href="{WA}">WhatsApp +91 70874 88961</a> &nbsp; <a href="{QUOTE}">Get a free quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>"""

faq = [
("What is the best time to visit the Little Rann of Kutch?",
 "November to February, according to Gujarat Tourism, when migratory birds such as flamingos and demoiselle cranes are on the wetlands and days are pleasant. December and January are the peak. The sanctuary opens on 16 October and closes on 15 June; Ahmedabad's IMD averages for January are 27.9°C by day and 12.4°C at night."),
("What are the Wild Ass Sanctuary timings?",
 "Gujarat Tourism lists the visiting hours as dawn to dusk, from 16 October to 15 June every year. In January that means roughly 7:25 am to 6:15 pm at Dasada. Safaris are run in two windows, starting around sunrise and ending at sunset, because the wild ass and birds are most active then."),
("Is the Little Rann of Kutch open in the monsoon?",
 "No. Gujarat closes all its sanctuaries and national parks to tourists from 15 June to 15 October each year, and the Gujarat Tourism page gives the Wild Ass Sanctuary's open season as 16 October to 15 June. The flat salt crust floods for weeks in the rains, so jeeps cannot drive on it."),
("What is the entry fee for the Wild Ass Sanctuary?",
 "The Gujarat Forest Department collects an entry permit and vehicle and camera fees at its check-posts, but neither Gujarat Tourism's sanctuary page nor the Forest Department website prints the amounts (checked 27 December 2026). Your resort or registered guide arranges the permit with the safari; ask for the official receipt."),
("How many wild asses are there in the Little Rann of Kutch?",
 "Gujarat's 2024 wild ass survey counted 7,672 Indian wild asses, up about 26% from 6,082 in 2020, across six districts. Surendranagar district, where Dasada lies, had the most at 2,705. The Indian wild ass, or khur, lives in the wild only in Gujarat, centred on this sanctuary."),
("How far is the Little Rann of Kutch from Ahmedabad?",
 "Dasada, the usual base on the sanctuary's eastern edge, is about 107 km from central Ahmedabad by road, roughly 1.5 to 2 hours. Gujarat Tourism gives about 103 km. The nearest railway station is Patadi, about 20–25 km away; Viramgam Junction, about 35 km away, has more trains."),
("Is the Little Rann of Kutch the same as the White Rann?",
 "No. The White Rann near Dhordo, where Rann Utsav is held, lies in the Great Rann north of Bhuj, about 300 km by road from Dasada. The Little Rann is a separate salt flat to the south-east and is visited for the wild ass, birds and salt pans. Many people combine the two on one Gujarat trip."),
]

faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in faq)
ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

body = f"""<p><strong>The Little Rann of Kutch is home to the Wild Ass Sanctuary, a 4,953 sq km salt flat in Gujarat, about 107 km west of Ahmedabad. It is open dawn to dusk from 16 October to 15 June; go from November to February for wild ass herds, flamingos and cranes. Book a sunrise or sunset jeep safari from Dasada.</strong></p>

<p><em>Last checked: 27 December 2026</em> — timings, season, area, birds and distances from Gujarat Tourism (page updated 25 December 2026); 2024 wild ass count from the Gujarat Forest and Environment Department's survey as reported by DeshGujarat; monsoon closure from the state's annual notice; weather from the India Meteorological Department (IMD) Climatological Tables 1991–2020, Ahmedabad station; road distances from OpenStreetMap routing.</p>

<div style="border:1px solid #d9c27a;background:#fffaf0;padding:16px 18px;border-radius:10px;margin:18px 0">
<h2 style="margin-top:0">Quick answer</h2>
<ul>
<li><strong>Open season:</strong> 16 October – 15 June (Gujarat Tourism). Closed in the monsoon, 15 June – 15 October.</li>
<li><strong>Timings:</strong> dawn to dusk. In January that is about 7:25 am – 6:15 pm at Dasada.</li>
<li><strong>Best months:</strong> November to February; December and January are the peak.</li>
<li><strong>Best time of day:</strong> sunrise to about 9:30 am, and the last 1.5 hours before sunset.</li>
<li><strong>How you see it:</strong> by open jeep safari with a registered guide; you cannot walk in.</li>
<li><strong>Entry fee:</strong> permit, vehicle and camera fees are paid to the Forest Department; amounts are not published online.</li>
<li><strong>Wild ass count:</strong> 7,672 in Gujarat's 2024 survey, up from 6,082 in 2020.</li>
<li><strong>Base:</strong> Dasada or Patdi (Surendranagar district), about 107 km / 1.5–2 h from Ahmedabad.</li>
</ul>
</div>

{lead}

<figure><img src="https://suzutravels.com/wp-content/uploads/2026/12/indian-wild-ass-little-rann-of-kutch.webp" alt="Indian wild ass family standing on the dry, flat ground of the Wild Ass Sanctuary in the Little Rann of Kutch, Gujarat" width="1280" height="1024" loading="lazy"><figcaption>A family of Indian wild ass (khur) on the Little Rann, November. Photo: Ranjan Ghosal, <a href="https://commons.wikimedia.org/wiki/File:Indian_wild_ass_(Ghudkhur)_family.jpg" target="_blank" rel="noopener">CC BY-SA 4.0, via Wikimedia Commons</a></figcaption></figure>

<h2>Wild Ass Sanctuary timings, season and fees (2026-27)</h2>
<table>
<thead><tr><th>Item</th><th>Detail</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Open season</td><td>16 October – 15 June every year</td><td><a href="{GT}" target="_blank" rel="noopener">Gujarat Tourism</a> (updated 25 Dec 2026)</td></tr>
<tr><td>Visiting hours</td><td>Dawn to dusk</td><td>Gujarat Tourism</td></tr>
<tr><td>Monsoon closure</td><td>15 June – 15 October (all Gujarat sanctuaries and national parks)</td><td><a href="{CLOSE}" target="_blank" rel="noopener">State notice, 2025</a></td></tr>
<tr><td>Weekly closed day</td><td>None listed</td><td>Gujarat Tourism</td></tr>
<tr><td>Area</td><td>4,953 sq km</td><td>Gujarat Tourism</td></tr>
<tr><td>Entry permit, vehicle and camera fees</td><td>Charged by the Forest Department; amounts not published online — your guide or resort arranges the permit</td><td>Checked 27 Dec 2026</td></tr>
<tr><td>Safari</td><td>Open jeep with a registered guide; Gujarat Tourism lists registered guides and operators with phone numbers</td><td>Gujarat Tourism</td></tr>
</tbody>
</table>
<p><small>We do not print unofficial fee figures. Neither Gujarat Tourism's sanctuary pages nor the Forest Department's website lists the amounts (checked 27 December 2026). Ask for the Forest Department receipt, and confirm what the safari price covers (jeep, driver-guide, permit, camera) before you set off. Under the Wild Life (Protection) Act, 1972, entry to a sanctuary is regulated (<a href="https://eparlib.sansad.in/bitstream/123456789/2979465/1/AU2261_xQKgxY.pdf" target="_blank" rel="noopener">Lok Sabha answer, 5 August 2024</a>), so only go in with a permitted vehicle.</small></p>

<h2>Best time to visit within the day</h2>
<table>
<thead><tr><th>Month</th><th>Sunrise at Dasada</th><th>Sunset at Dasada</th><th>Best safari start</th></tr></thead>
<tbody>
<tr><td>Mid-December</td><td>7:16 am</td><td>5:59 pm</td><td>7:00 am or 4:15 pm</td></tr>
<tr><td>Mid-January</td><td>7:26 am</td><td>6:16 pm</td><td>7:10 am or 4:30 pm</td></tr>
<tr><td>Mid-February</td><td>7:15 am</td><td>6:37 pm</td><td>7:00 am or 4:50 pm</td></tr>
<tr><td>Mid-March</td><td>6:52 am</td><td>6:51 pm</td><td>6:40 am or 5:00 pm</td></tr>
</tbody>
</table>
<ul>
<li><strong>Sunrise to about 9:30 am (best):</strong> herds move and graze, birds are active on the wetlands, and the low light is soft on the flat ground.</li>
<li><strong>10 am – 3 pm:</strong> heat shimmer and mirages flatten everything; animals rest. Use this for the salt pans, lunch and a rest.</li>
<li><strong>The last 1.5 hours before sunset:</strong> the second good window, with long shadows and the famous Rann sunset. Jeeps must be out of the sanctuary by dusk.</li>
</ul>
<p><small>Sunrise and sunset times are calculated for Dasada (23.32°N, 71.83°E) and are accurate to a few minutes.</small></p>

<h2>Little Rann of Kutch month by month</h2>
<table>
<thead><tr><th>Month</th><th>Ahmedabad day / night (°C)</th><th>Rain (mm)</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Mid-October</td><td>–</td><td>–</td><td>Sanctuary reopens on 16 October; ground may still be wet in parts</td></tr>
<tr><td>November</td><td>33.1 / 17.2</td><td>1.9</td><td>Migrant birds arriving; good light, warm afternoons</td></tr>
<tr><td><strong>December</strong></td><td>29.5 / 13.6</td><td>0.9</td><td><strong>Peak season: flamingos, cranes, wild ass herds; resorts busiest at Christmas–New Year</strong></td></tr>
<tr><td><strong>January</strong></td><td>27.9 / 12.4</td><td>1.2</td><td><strong>Peak; coldest mornings, clearest skies</strong></td></tr>
<tr><td>February</td><td>31.0 / 14.6</td><td>0.6</td><td>Still very good; birds start leaving late in the month</td></tr>
<tr><td>March</td><td>35.8 / 19.6</td><td>1.1</td><td>Hot by midday; wild ass easy to see, fewer birds</td></tr>
<tr><td>April – mid-June</td><td>39.7 – 41.8 / 24.2 – 27.7</td><td>2.5 – 84</td><td>Very hot; only sunrise safaris are comfortable. Closes 15 June</td></tr>
<tr><td>Mid-June – mid-October</td><td>–</td><td>–</td><td>Closed for the monsoon; the Rann floods</td></tr>
</tbody>
</table>
<p><small>Temperatures and rain are IMD 1991–2020 averages for Ahmedabad, about 100 km east; the open salt flat is usually colder at dawn and hotter at midday than the city. Best months from <a href="{GT}" target="_blank" rel="noopener">Gujarat Tourism</a>. For the White Rann near Bhuj, see our <a href="https://suzutravels.com/rann-of-kutch-weather/">Rann of Kutch weather</a> guide.</small></p>

<h2>What you will see</h2>
<p><strong>Indian wild ass (khur):</strong> the sanctuary exists for this sub-species, which survives in the wild only in Gujarat. The state's 10th wild ass survey in 2024 counted <strong>7,672</strong> animals, up about 26% from 6,082 in 2020 and from just 720 in 1976 (<a href="{CENSUS}" target="_blank" rel="noopener">DeshGujarat, 7 October 2024</a>). Surendranagar district, around Dasada and Patdi, had the most at 2,705, followed by Kutch (1,993), Patan (1,615), Banaskantha (710) and Morbi (642).</p>
<p><strong>Birds:</strong> in winter the shallow wetlands draw greater flamingos, Eurasian wigeon, common teal and demoiselle cranes (Gujarat Tourism). Wikipedia notes at least 70,000 bird nests and pairs recorded in the sanctuary.</p>
<p><strong>Landscape:</strong> a cracked, white-grey salt flat broken by about 74 raised grassy islands called <em>bets</em>, which stay dry when the Rann floods in the monsoon (<a href="{WIKI}" target="_blank" rel="noopener">Wikipedia</a>). The area also supplies a large share of India's salt; you will pass salt-pan workers' camps on the way in, so ask before you photograph people.</p>

<h2>How to reach the Little Rann of Kutch</h2>
<table>
<thead><tr><th>From</th><th>To Dasada by road</th><th>Time</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Ahmedabad (Ashram Road)</td><td>about 107 km</td><td>1.5 – 2 h</td><td>Via Viramgam; leave by 5:15 am for a sunrise safari</td></tr>
<tr><td>Ahmedabad Junction (Kalupur)</td><td>about 96 km</td><td>1.5 – 2 h</td><td>Main long-distance station for trains from Delhi and Mumbai</td></tr>
<tr><td>Ahmedabad airport (AMD)</td><td>about 105 km</td><td>1.5 – 2 h</td><td>Nearest airport</td></tr>
<tr><td>Viramgam Junction</td><td>about 35 km</td><td>35 – 45 min</td><td>Junction with more trains than Patadi</td></tr>
<tr><td>Patadi (Patdi) station</td><td>about 20 km</td><td>30 min</td><td>Nearest railway station (Gujarat Tourism); few trains, taxis must be pre-booked</td></tr>
<tr><td>Rajkot</td><td>about 182 km</td><td>3 h</td><td>Good if you are coming from Saurashtra or Gir</td></tr>
<tr><td>Bhuj</td><td>about 296 km</td><td>5 h</td><td>Route for combining with the White Rann and Rann Utsav</td></tr>
</tbody>
</table>
<p>There is no metro or regular bus that suits a sunrise safari. The practical way is a private cab from Ahmedabad or a stay near Dasada, where resorts and guides pick you up for the safari. Ahmedabad Metro helps only within the city.</p>

<h2>Tips for a good safari</h2>
<ul>
<li>Wear layers for the open jeep: January dawns on the flat are cold and windy, and noon can be hot.</li>
<li>Carry binoculars, water, a cap and sunscreen; there is no shade on the Rann.</li>
<li>Stay in the vehicle near animals and keep your distance. The Forest Department's rules ban horns, fast driving, fires, alcohol and pets, and ask visitors to wear muted colours (<a href="{RULES}" target="_blank" rel="noopener">do's and don'ts</a>).</li>
<li>Book Christmas–New Year and mid-January dates early. Makar Sankranti is on Friday 15 January 2027, and Uttarayan fills Ahmedabad hotels — see our <a href="https://suzutravels.com/makar-sankranti-2027/">Makar Sankranti 2027 guide</a>.</li>
<li>After unseasonal rain, parts of the Rann can turn soft and safaris may be shortened. Ask your guide the evening before.</li>
</ul>

<h2>Plan a Gujarat winter around it</h2>
<p>Two nights near Dasada give you three safaris. Stop at <a href="https://suzutravels.com/nal-sarovar-bird-sanctuary/">Nal Sarovar</a> for boat birding on the way from Ahmedabad, then drive west to the White Rann during <a href="https://suzutravels.com/rann-utsav/">Rann Utsav</a>, the <a href="https://suzutravels.com/road-to-heaven-kutch/">Road to Heaven</a> and the sights on our <a href="https://suzutravels.com/places-to-visit-in-kutch/">places to visit in Kutch</a> list. International visitors can read our <a href="https://suzutravels.com/india-tours/rann-of-kutch/">Rann of Kutch guide for international travellers</a>.</p>

<h2>Little Rann of Kutch — FAQ</h2>
{faq_html}

{lead}

<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
"""

out = pathlib.Path(__file__).with_name("content.html")
out.write_text(body, encoding="utf-8")
print(len(body), hashlib.sha256(body.encode()).hexdigest())
for q, a in faq: print(len(a.split()), q)
