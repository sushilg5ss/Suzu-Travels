import json, hashlib, urllib.parse, re, html as H

wa_text = "Hi Suzu Travels, I read your guide on Dudhwa National Park. Please plan my trip for <dates>"
WA = "https://wa.me/917087488961?text=" + urllib.parse.quote(wa_text)
Q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Dudhwa"
SRC = "https://ecotourism.up.gov.in/Zoo/DudhwaNationalParktarrif"

def cta(lead):
    return (f'<div style="padding:18px 20px;border:1px solid #d9c27a;border-radius:12px;background:#fffaf0;margin:22px 0">'
            f'<p><strong>{lead}</strong></p>'
            f'<p><a href="{WA}" rel="nofollow">WhatsApp us your dates</a> '
            f'<a href="{Q}">Get a costed quote</a> '
            f'<a href="tel:+917087488961">Call +91 70874 88961</a></p>'
            f'<p style="font-size:14px">Suzu Travels is an HP Tourism registered travel agent, Reg. No. DTO-MND-11-243/2022 (<a href="https://suzutravels.com/certificates/">certificates</a>). Dudhwa trips are priced on request: we send a costed quote in 24 hours.</p></div>')

faqs = [
 ("When is Dudhwa National Park open?",
  "UP Wildlife Tourism, the state forest corporation's booking portal, gives the visiting season as 15 November to 15 June. The park is closed to tourists through the monsoon. December to February are the coolest safari months with misty mornings; March to May bring hotter days but more animals at the waterholes. Checked December 2026."),
 ("What is the Dudhwa safari price?",
  "On the official portal (checked December 2026), a safari vehicle for up to 7 people from the Dudhwa National Park departure point costs ₹4,000, or ₹800 per person for a shared seat (seats are booked offline only). From the Dudhwa Tourism premises it is ₹5,000 per vehicle or ₹1,000 per person. Guide and road fee are included. The park entry fee is extra: ₹250 per Indian adult per trip."),
 ("What are the Dudhwa safari timings?",
  "In winter the morning safari runs 7:00 to 10:00 am and the evening safari from 3:00 pm until just before sunset. In summer the morning shift is 6:00 to 9:00 am and the evening shift starts at 4:30 pm. For the evening shift the last entry is 4:00 pm. These are the shifts printed on the UP Wildlife Tourism tariff page, checked December 2026."),
 ("How do I reach Dudhwa National Park from Lucknow?",
  "Lucknow airport is the nearest airport. By road the official route is Lucknow – Sitapur – Lakhimpur – Gola – Khutar – Mailani – Palia – Dudhwa, about 228 km per UP Wildlife Tourism (the Kheri district site lists 219 km and 248 km routes). Our routing check gives about 220 km and 3 hours of pure driving; with town traffic and stops plan for a longer day."),
 ("Can I see a tiger and a rhino in Dudhwa?",
  "Tigers live here, but Dudhwa's tall grass and sal forest make sightings far from certain, so treat a tiger as a bonus. One-horned rhinos were brought back in 1984–85 from Assam and Nepal and live in a rhino area of the park; Wikipedia, citing the Times of India, puts the number at 46 in 2024. Swamp deer (barasingha), spotted deer and over 450 bird species are the dependable sights."),
 ("Where can I stay inside Dudhwa?",
  "The forest corporation runs cottages at the Dudhwa tourism complex, bookable on ecotourism.up.gov.in. For Indian guests the listed rate is ₹4,500 a night single and ₹4,900 double, plus taxes; a 10-bed dormitory is ₹10,000 a night. Check-in is 1 pm and check-out 11 am. Private stays are in and around Palia Kalan, about 10 km away."),
 ("How many days do I need for Dudhwa?",
  "Two nights is the sensible minimum: arrive by afternoon on day 1, take a morning and an evening safari on day 2, and a last morning safari before you drive out on day 3. That gives three game drives. Add a day if you also want to visit Kishanpur Wildlife Sanctuary, about 30 km away, or pair the trip with Lucknow."),
]

faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)
ld = {"@context": "https://schema.org", "@type": "FAQPage",
      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

body = f"""
<p><strong>Dudhwa National Park is Uttar Pradesh's tiger and rhino reserve in the Terai of Lakhimpur Kheri, on the Nepal border. It is open to visitors from 15 November to 15 June. A safari jeep for up to 7 people costs ₹4,000 (or ₹800 a seat) plus a ₹250 entry fee per Indian adult, and Lucknow is about 228 km away by road.</strong></p>

<div style="padding:18px 20px;border:1px solid #cfe3d8;border-radius:12px;background:#f4faf6;margin:18px 0">
<p><strong>Quick answer (checked December 2026, UP Wildlife Tourism official portal)</strong></p>
<ul>
<li><strong>Season:</strong> 15 November to 15 June (closed in the monsoon). Best for cool weather: December to February; best for sightings at waterholes: March to May.</li>
<li><strong>Safari:</strong> ₹4,000 per vehicle (7 people) or ₹800 per person, guide and road fee included.</li>
<li><strong>Entry fee:</strong> ₹250 per Indian adult, ₹100 per child over 5, per trip.</li>
<li><strong>Winter timings:</strong> 7:00–10:00 am and 3:00 pm to sunset (last evening entry 4:00 pm).</li>
<li><strong>Reach:</strong> fly to Lucknow, then about 228 km by road via Sitapur, Lakhimpur and Palia.</li>
<li><strong>Stay:</strong> forest cottages from ₹4,500 a night (Indian guests), or hotels in Palia Kalan.</li>
</ul></div>
{cta("Planning Dudhwa for January–March? Tell us your dates and group size; we check cottage and safari availability and send a costed plan.")}

<h2>Dudhwa National Park at a glance</h2>
<p>Dudhwa sits in the Terai belt of northern Uttar Pradesh, a flat plain of tall grassland, marshes and some of the finest sal forest in India, along the Mohana and Suheli rivers. It began as a swamp deer sanctuary in 1958, became a national park in January 1977 and, together with Kishanpur and Katarniaghat wildlife sanctuaries, was declared the Dudhwa Tiger Reserve in 1987. The conservationist Billy Arjan Singh, who lived at Tiger Haven next to the park, pushed for its protection.</p>
<table>
<thead><tr><th>Fact</th><th>Detail</th></tr></thead>
<tbody>
<tr><td>District</td><td>Lakhimpur Kheri, Uttar Pradesh, next to the Nepal border</td></tr>
<tr><td>Area</td><td>National park about 490 sq km with a 190 sq km buffer (Wikipedia); tiger reserve about 811 sq km (UP Wildlife Tourism)</td></tr>
<tr><td>Landscape</td><td>Sal forest, tall grassland, marshes, lakes; elevation about 150–182 m</td></tr>
<tr><td>Key animals</td><td>Tiger, one-horned rhino, swamp deer (barasingha), hog deer, spotted deer, sambar, leopard, sloth bear, elephant</td></tr>
<tr><td>Birds</td><td>Over 450 species per the official portal, incl. Bengal florican, hornbills, sarus crane, fishing eagles and winter migrants</td></tr>
<tr><td>Nearest town</td><td>Palia Kalan, about 10 km</td></tr>
<tr><td>Booking</td><td>ecotourism.up.gov.in (UP Forest Corporation); shared seats offline only</td></tr>
</tbody></table>
<p>Animal counts change. Wikipedia, citing news reports, gives swamp deer rising to 6,137 in 2022 (from 3,691 in 1977) and 46 rhinos in 2024. Read these as indications, not a promise of what you will see on a drive.</p>

<h2>Safari price, entry fee and timings (official, December 2026)</h2>
<p>All figures below are from the <a href="{SRC}" rel="nofollow">Dudhwa tariff page on UP Wildlife Tourism</a>, checked December 2026. Rates can change; the portal says the tariff on the date of visit applies.</p>
<table>
<thead><tr><th>Safari departure point</th><th>Full vehicle (up to 7)</th><th>Per person (offline only)</th></tr></thead>
<tbody>
<tr><td>Dudhwa National Park</td><td>₹4,000</td><td>₹800</td></tr>
<tr><td>Dudhwa Tourism premises</td><td>₹5,000</td><td>₹1,000</td></tr>
</tbody></table>
<p>Guide fee and road fee are included in the safari charge. Photography charges are as per UP Forest Department rules and are not included.</p>
<table>
<thead><tr><th>Entry fee (per person, per trip)</th><th>Indian</th><th>Foreign</th></tr></thead>
<tbody>
<tr><td>Adult</td><td>₹250</td><td>₹2,000</td></tr>
<tr><td>Child over 5 years</td><td>₹100</td><td>₹1,400</td></tr>
</tbody></table>
<table>
<thead><tr><th>Season</th><th>Morning safari</th><th>Evening safari</th></tr></thead>
<tbody>
<tr><td>Winter</td><td>7:00–10:00 am</td><td>3:00 pm to before sunset</td></tr>
<tr><td>Summer</td><td>6:00–9:00 am</td><td>4:30 pm to before sunset</td></tr>
</tbody></table>
<p>For the evening shift, the last entry time is 4:00 pm. The portal does not give an exact date when the winter timings switch to summer timings; confirm it when you book.</p>
<p><strong>Example, worked out from the official rates:</strong> one Indian adult taking two shared-seat safaris pays 2 × ₹800 + 2 × ₹250 = ₹2,100. A family of four hiring a full vehicle for one safari pays ₹4,000 + 4 × ₹250 = ₹5,000 (children over 5 pay ₹100 entry instead of ₹250).</p>

<h2>Best time to visit Dudhwa</h2>
<p>The park welcomes visitors from 15 November to 15 June. Wikipedia describes the climate as humid subtropical with dry winters: from mid-October to mid-March temperatures stay between about 20 and 30 °C, while the year ranges from about 6 °C on winter nights to 45 °C in summer.</p>
<table>
<thead><tr><th>Months</th><th>Park</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>15 Nov – Feb</td><td>Open</td><td>Cool, often foggy mornings, cold nights; winter migratory birds on the lakes; grass still tall, so big-cat sightings are harder</td></tr>
<tr><td>March – April</td><td>Open</td><td>Warmer days, grass thins out or is burnt, better visibility; good all-round months</td></tr>
<tr><td>May – 15 June</td><td>Open</td><td>Hot (into the 40s °C); animals gather at water; take the early morning shift</td></tr>
<tr><td>16 June – 14 Nov</td><td>Closed to tourists</td><td>Monsoon; the Terai floods and tracks are shut</td></tr>
</tbody></table>
<p><strong>Honest note on winter:</strong> January fog in the Terai can be thick until mid-morning, and the drive from Lucknow is slower in fog. Pack warm layers for open jeeps; dawn safaris are cold.</p>

<h2>How to reach Dudhwa National Park</h2>
<table>
<thead><tr><th>From</th><th>Road distance</th><th>Route / note</th></tr></thead>
<tbody>
<tr><td>Lucknow</td><td>about 228 km (official portal)</td><td>Lucknow – Sitapur – Lakhimpur – Gola – Khutar – Mailani – Palia – Dudhwa; Kheri district lists 219 km and 248 km route options. OSRM routing: about 220 km, 3 h without stops</td></tr>
<tr><td>New Delhi</td><td>about 427 km (official portal)</td><td>Delhi – Moradabad – Bareilly – Pilibhit – Khutar – Mailani – Palia – Dudhwa; OSRM: about 445 km</td></tr>
<tr><td>Bareilly</td><td>about 178 km (OSRM)</td><td>Via Pilibhit or Shahjahanpur side</td></tr>
<tr><td>Pilibhit</td><td>about 133 km (OSRM)</td><td>Easy to combine with Pilibhit Tiger Reserve</td></tr>
</tbody></table>
<ul>
<li><strong>By air:</strong> Lucknow (Chaudhary Charan Singh International Airport) is the nearest airport with flights from major Indian cities.</li>
<li><strong>By train:</strong> the Kheri district website lists the nearest railheads as Dudhwa (4 km), Palia (10 km) and Mailani (37 km). That page was last updated in 2018 and the line has seen gauge-conversion work, so check current trains on NTES before relying on rail. Most visitors take a train or flight to Lucknow and drive from there.</li>
<li><strong>By road:</strong> the last stretch runs through small towns and sugarcane country. A private car from Lucknow is the simplest option.</li>
</ul>
<p>Sources: <a href="https://ecotourism.up.gov.in/zoo/dudhwaNationalpark?category=2&amp;destinationId=102" rel="nofollow">UP Wildlife Tourism, Dudhwa overview</a> and <a href="https://kheri.nic.in/tourist-place/dudhwa-national-park/" rel="nofollow">Lakhimpur Kheri district (NIC)</a>, both checked December 2026; road times computed with OSRM.</p>

<h2>Where to stay</h2>
<table>
<thead><tr><th>Forest cottage (official tariff)</th><th>Indian guests</th><th>Foreign guests</th></tr></thead>
<tbody>
<tr><td>Cottage, single occupancy</td><td>₹4,500 / night</td><td>₹12,600 / night</td></tr>
<tr><td>Cottage, double occupancy</td><td>₹4,900 / night</td><td>₹14,400 / night</td></tr>
<tr><td>Dormitory (10 beds)</td><td>₹10,000 / night</td><td>₹32,000 / night</td></tr>
</tbody></table>
<p>Check-in 1:00 pm, check-out 11:00 am. Extra bed ₹1,500 a night for Indians (maximum one per room, three people per room). One child up to 5 stays free without an extra bed. Taxes are extra. Cancellation 11+ days before check-in is fully refunded, 10 to 4 days 75%, and 3 days or less nothing. Power for fans and lights depends on supply and solar.</p>

<h2>2-day Dudhwa plan from Lucknow</h2>
<table>
<thead><tr><th>Day</th><th>Plan</th></tr></thead>
<tbody>
<tr><td>Day 1</td><td>Leave Lucknow early, drive about 228 km via Sitapur and Lakhimpur. Check in by 1 pm, lunch, evening safari (last entry 4:00 pm in winter).</td></tr>
<tr><td>Day 2</td><td>Morning safari 7:00–10:00 am (winter). Rest, birdwatching around the complex. Second evening safari, or a drive to Kishanpur Wildlife Sanctuary (about 30 km).</td></tr>
<tr><td>Day 3</td><td>Last morning safari, then drive back to Lucknow by evening, or continue to Pilibhit Tiger Reserve.</td></tr>
</tbody></table>
<p>Extend the trip: two days in <a href="https://suzutravels.com/places-to-visit-in-lucknow/">Lucknow</a> for the Imambaras and food streets, then east to <a href="https://suzutravels.com/places-to-visit-in-ayodhya/">Ayodhya</a> and <a href="https://suzutravels.com/places-to-visit-in-varanasi/">Varanasi</a>. If rhinos are your main goal and you can travel further, compare with <a href="https://suzutravels.com/india-tours/kaziranga-national-park/">Kaziranga in Assam</a>, or see our park-by-park <a href="https://suzutravels.com/india-safari/">India safari guide</a>.</p>

<h2>Practical tips</h2>
<ul>
<li>Book cottages and full-vehicle safaris early for weekends and the Christmas–New Year week; shared seats are sold offline at the park.</li>
<li>Carry ID; entry tickets can be checked against the portal's ticket validator.</li>
<li>Wear muted colours, keep quiet in the jeep and never ask the driver to leave the track.</li>
<li>Mobile signal is patchy inside the forest. Keep cash for small purchases in Palia.</li>
<li>Official contact numbers on the portal: Field Director office, Lakhimpur Kheri 05278-252106; DLM office 05872-252055.</li>
</ul>

{cta("Want Dudhwa with Lucknow or Ayodhya? WhatsApp us your dates and we will send a day-by-day plan with a costed quote.")}

<h2>FAQ</h2>
{faq_html}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<p style="font-size:14px">Photo: spotted deer in Dudhwa National Park, by Koshy Koshy, CC BY 2.0, via Wikimedia Commons. Facts checked December 2026 against UP Wildlife Tourism (ecotourism.up.gov.in), the Lakhimpur Kheri district website and Wikipedia.</p>
"""
body = re.sub(r"\n\s*\n", "\n", body).strip()
open("/home/claude/suzu-travels/state-sprint-east/dudhwa.html", "w").write(body)
txt = re.sub(r"<script.*?</script>", "", body, flags=re.S)
words = len(H.unescape(re.sub(r"<[^>]+>", " ", txt)).split())
print("words", words, "bytes", len(body.encode()))
print("sha", hashlib.sha256(body.encode()).hexdigest())
for b in ["24/7","24x7","guarantee","most trusted","No.1","verified","vetted"]:
    if b.lower() in body.lower(): print("BANNED", b)
for q,a in faqs: print(len(a.split()), q)
