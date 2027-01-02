import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Hanuman Jayanti 2027. Please plan my trip for 17-20 April 2027")
q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Shimla"
D='https://www.drikpanchang.com/'
faq = [
("Hanuman Jayanti 2027 kab hai?", "North India mein Hanuman Jayanti 2027 Mangalvar, 20 April 2027 ko hai (Chaitra Purnima). Drik Panchang ke anusaar Purnima tithi 20 April subah 4:51 baje shuru hokar 21 April subah 3:56 baje khatam hogi, isliye 20 April ka poora din puja ke liye hai."),
("What is the date of Hanuman Jayanti 2027?", "In north India Hanuman Jayanti 2027 is on Tuesday, 20 April 2027, the Chaitra Purnima. Andhra Pradesh and Telangana mark it on Monday, 31 May, Karnataka on Saturday, 11 December, and Tamil Nadu on Thursday, 7 January and again on Monday, 27 December 2027 (Drik Panchang)."),
("What is the puja time for Hanuman Jayanti 2027?", "Purnima tithi begins at 4:51 AM on 20 April 2027 and ends at 3:56 AM on 21 April (New Delhi, Drik Panchang). So the whole of Tuesday, 20 April is the festival day. Temples usually hold their biggest aarti and the birth celebration early in the morning, so reach by sunrise."),
("Is Hanuman Jayanti a holiday in 2027?", "It is not on the central government's 2027 holiday list (DoPT). But Mahavir Jayanti on Monday, 19 April is a gazetted holiday, so Saturday 17 to Monday 19 April is a three-day weekend. Take Tuesday 20 April as leave and you can be at a Hanuman temple on the festival day itself."),
("Which temples are best to visit on Hanuman Jayanti?", "Popular choices are Jakhu Temple in Shimla, with its 108-ft statue, Salasar Balaji in Churu and Mehandipur Balaji in Dausa (Rajasthan), Hanuman Garhi in Ayodhya and Sankat Mochan in Varanasi. All are very crowded on the day, so arrive early, carry little and keep phones in the car where temples ban them."),
("Why is Tamil Hanumath Jayanthi in January 2027?", "Tamil Nadu follows a different calendar and keeps Hanumath Jayanthi on the Amavasya of the Margazhi (Margashirsha) month. In 2027 that falls twice in the Gregorian year: Thursday, 7 January and Monday, 27 December. Temples in Tamil Nadu celebrate on those days, not in April."),
]
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in faq]}
box = lambda inner: f'<div style="padding:16px;border:1px solid #0f766e;background:#f0fdf9;border-radius:10px;margin:18px 0">{inner}</div>'
cta = f'<p><a href="{q}">Get a free quote</a> · <a href="{wa}">WhatsApp us</a> · <a href="tel:+917087488961">Call +91 70874 88961</a></p>'
h = f'''<p><strong>Hanuman Jayanti 2027 is on Tuesday, 20 April 2027, the full moon (Chaitra Purnima) in north India. Purnima tithi runs from 4:51 AM on 20 April to 3:56 AM on 21 April (New Delhi), so the whole Tuesday is the festival day. It is not a central holiday, but Mahavir Jayanti on Monday 19 April is, which makes a long weekend for a temple trip.</strong></p>

<p><em>Last checked: 2 Jan 2027 — dates and tithi from Drik Panchang (north, Telugu, Kannada, Tamil and Diwali pages for 2027), holidays from the DoPT holiday list 2027.</em></p>

<div style="padding:16px;border:1px solid #d9c27a;background:#fffaf0;border-radius:10px;margin:18px 0">
<p><strong>Quick answer</strong></p>
<ul>
<li><strong>Date (north India):</strong> Tuesday, 20 April 2027 — Chaitra Purnima</li>
<li><strong>Purnima tithi:</strong> 4:51 AM, 20 Apr to 3:56 AM, 21 Apr 2027 (New Delhi)</li>
<li><strong>Andhra Pradesh &amp; Telangana:</strong> Monday, 31 May 2027 (41-day deeksha starts 20 April)</li>
<li><strong>Karnataka:</strong> Saturday, 11 December 2027</li>
<li><strong>Tamil Nadu (Hanumath Jayanthi):</strong> Thursday, 7 January 2027 and Monday, 27 December 2027</li>
<li><strong>Holiday:</strong> not on the central list; Mahavir Jayanti, Mon 19 April, is gazetted → long weekend 17–19 April</li>
</ul>
</div>

{box('<p><strong>Plan a Hanuman Jayanti trip with Suzu</strong> — hotel + cab + guide for Jakhu (Shimla), Salasar and Mehandipur Balaji or Ayodhya, costed quote in 24 hours.</p>'+cta)}

<h2>Hanuman Jayanti 2027 date and puja time</h2>
<p>Hanuman Jayanti marks the birth of Hanuman (Bajrangbali, Anjaneya). Most of north and west India keeps it on the full moon of Chaitra, about five days after Ram Navami. In 2027 that full moon falls on a <strong>Tuesday</strong> — the weekday devotees already give to Hanuman — so expect bigger crowds than usual at every Hanuman temple.</p>
<table>
<thead><tr><th>Item (New Delhi)</th><th>2027</th></tr></thead>
<tbody>
<tr><td>Day and date</td><td>Tuesday, 20 April 2027</td></tr>
<tr><td>Purnima tithi begins</td><td>4:51 AM, 20 April 2027</td></tr>
<tr><td>Purnima tithi ends</td><td>3:56 AM, 21 April 2027</td></tr>
<tr><td>Ram Navami (five days before)</td><td>Thursday, 15 April 2027</td></tr>
<tr><td>Mahavir Jayanti (day before)</td><td>Monday, 19 April 2027</td></tr>
</tbody>
</table>
<p>Source: <a href="{D}festivals/hanuman-jayanti/hanuman-jayanti-date-time.html?year=2027" rel="nofollow noopener" target="_blank">Drik Panchang — Hanuman Jayanti 2027</a> (checked Jan 2027). Tithi times change a few minutes by city.</p>

<h2>Hanuman Jayanti 2027 in different states</h2>
<p>India does not keep one single Hanuman Jayanti. The date depends on the regional calendar, so check which one your temple follows before you travel.</p>
<table>
<thead><tr><th>Region</th><th>2027 date</th><th>Calendar rule</th></tr></thead>
<tbody>
<tr><td>North and west India (most states)</td><td>Tue, 20 April</td><td>Chaitra Purnima</td></tr>
<tr><td>Andhra Pradesh, Telangana</td><td>Mon, 31 May</td><td>Vaishakha Krishna Dashami; 41-day deeksha from Chaitra Purnima (20 April)</td></tr>
<tr><td>Karnataka (Hanuman Vratam)</td><td>Sat, 11 December</td><td>Margashirsha Shukla Trayodashi</td></tr>
<tr><td>Tamil Nadu (Hanumath Jayanthi)</td><td>Thu, 7 January and Mon, 27 December</td><td>Margazhi (Margashirsha) Amavasya — falls twice in 2027</td></tr>
<tr><td>Diwali Hanuman Puja (Gujarat; Hanumangarhi, Ayodhya keeps its Janmotsav the day before Diwali puja)</td><td>Wed, 27 October (Drik's Diwali Hanuman Puja date)</td><td>Kartika Krishna Chaturdashi (Kali Chaudas)</td></tr>
</tbody>
</table>
<p>Sources: Drik Panchang 2027 pages for <a href="{D}telugu/festivals/hanuman-jayanthi/hanuman-jayanthi-date-time.html?year=2027" rel="nofollow noopener" target="_blank">Telugu</a>, <a href="{D}kannada/festivals/hanuman-jayanti/hanuman-jayanti-date-time.html?year=2027" rel="nofollow noopener" target="_blank">Kannada</a>, <a href="{D}festivals/hanuman-jayanti/tamil-hanumath-jayanthi-date.html?year=2027" rel="nofollow noopener" target="_blank">Tamil</a> and <a href="{D}diwali/hanuman-puja/hanuman-puja-date-time.html?year=2027" rel="nofollow noopener" target="_blank">Diwali Hanuman Puja</a> (checked Jan 2027). For the full year see our <a href="https://suzutravels.com/india-festival-calendar-2027/">India festival calendar 2027</a>.</p>

<h2>Is Hanuman Jayanti a holiday? The April 2027 long weekend</h2>
<p>Hanuman Jayanti is <strong>not</strong> in the central government's 2027 list of gazetted or restricted holidays (DoPT Office Memorandum, checked Jan 2027); some states give a local holiday. What helps is the week around it:</p>
<table>
<thead><tr><th>Dates</th><th>Days off</th><th>Leave needed</th></tr></thead>
<tbody>
<tr><td>Sat 17 – Mon 19 April</td><td>3 (Mahavir Jayanti Monday, gazetted)</td><td>None</td></tr>
<tr><td>Sat 17 – Tue 20 April</td><td>4, ending on Hanuman Jayanti</td><td>1 (Tue 20)</td></tr>
<tr><td>Thu 15 – Tue 20 April</td><td>6, Ram Navami to Hanuman Jayanti</td><td>2 (Fri 16, Tue 20)</td></tr>
</tbody>
</table>
<p>More breaks in our <a href="https://suzutravels.com/long-weekends-2027/">long weekends 2027</a> list and the <a href="https://suzutravels.com/chaitra-navratri-2027/">Chaitra Navratri 2027</a> guide, which ends on Ram Navami.</p>

<h2>Where to go for Hanuman Jayanti 2027</h2>
<table>
<thead><tr><th>Temple</th><th>Where</th><th>Why go on the day</th><th>Our guide</th></tr></thead>
<tbody>
<tr><td>Jakhu Temple</td><td>Shimla, Himachal (~2,450 m)</td><td>Shimla's highest point and a 108-ft Hanuman statue; cool April weather</td><td><a href="https://suzutravels.com/pilgrimage-tours/jakhu-temple/">Jakhu Temple</a></td></tr>
<tr><td>Salasar Balaji</td><td>Churu, Rajasthan</td><td>Chaitra Purnima is one of its two big melas</td><td><a href="https://suzutravels.com/pilgrimage-tours/salasar-balaji/">Salasar Balaji</a></td></tr>
<tr><td>Mehandipur Balaji</td><td>Dausa, Rajasthan</td><td>Major Balaji shrine on the Jaipur–Agra side; pairs with Salasar and Khatu Shyam</td><td><a href="https://suzutravels.com/pilgrimage-tours/mehandipur-balaji/">Mehandipur Balaji</a></td></tr>
<tr><td>Hanuman Garhi</td><td>Ayodhya, UP</td><td>Hilltop Hanuman temple next to the Ram Mandir route</td><td><a href="https://suzutravels.com/places-to-visit-in-ayodhya/">Places to visit in Ayodhya</a></td></tr>
<tr><td>Sankat Mochan</td><td>Varanasi, UP</td><td>Kashi's best-known Hanuman temple, near BHU</td><td><a href="https://suzutravels.com/places-to-visit-in-varanasi/">Places to visit in Varanasi</a></td></tr>
</tbody>
</table>
<p>Temple trusts rarely publish festival-day schedules in advance. Check our temple guides for regular darshan hours and confirm the day's timings locally.</p>

<figure><img src="https://suzutravels.com/wp-content/uploads/2027/01/hanuman-jayanti-2027-jakhu-hanuman-statue-shimla.webp" alt="Close view of the head and shoulder of the tall orange-red Hanuman statue at Jakhu temple, Shimla, against a grey sky" width="1600" height="1200" loading="lazy" /><figcaption>The 108-ft Hanuman statue at Jakhu, Shimla. Photo: Jishnu Mohan, Wikimedia Commons, CC BY-SA 4.0.</figcaption></figure>

<h2>Best time to visit within the day</h2>
<ul>
<li><strong>Sunrise to 9 AM:</strong> the Purnima starts at 4:51 AM, so the morning aarti and birth celebration are the main event. Rajasthan shrines open about 6 AM (our Salasar and Mehandipur guides) — arrive then, before the heat and the queue.</li>
<li><strong>Late morning at Jakhu:</strong> in Shimla, go up before noon; afternoon clouds and Tuesday crowds build later. Keep glasses, caps and food out of sight — the monkeys are famous.</li>
<li><strong>Avoid 12–4 PM in Rajasthan and UP:</strong> April afternoons are hot in Churu, Dausa, Ayodhya and Varanasi; rest and return for the evening aarti.</li>
</ul>

<h2>How to reach the main Hanuman temples</h2>
<table>
<thead><tr><th>Temple</th><th>Nearest railway</th><th>By road</th></tr></thead>
<tbody>
<tr><td>Jakhu, Shimla</td><td>Shimla station (Kalka–Shimla toy train), or Chandigarh for mainline trains</td><td>Chandigarh → Shimla ~122 km; Delhi → Shimla ~385 km; then ~2.5 km walk up from the Ridge, or ropeway/taxi</td></tr>
<tr><td>Salasar Balaji</td><td>Sujangarh, ~26 km</td><td>Jaipur ~170 km; Delhi ~320 km</td></tr>
<tr><td>Mehandipur Balaji</td><td>Bandikui Junction, ~35 km</td><td>Jaipur ~103 km; Delhi ~265 km</td></tr>
<tr><td>Hanuman Garhi, Ayodhya</td><td>Ayodhya Dham (closest to the temples)</td><td>Lucknow ~135 km</td></tr>
<tr><td>Sankat Mochan, Varanasi</td><td>Varanasi Junction / Banaras</td><td>Inside the city, near BHU</td></tr>
</tbody>
</table>
<p>Road distances: OSRM routing (checked Jan 2027) and our temple guides; hill drives take longer than the distance suggests.</p>

<h2>How to plan a trip around Hanuman Jayanti 2027</h2>
<ul>
<li><strong>Shimla long weekend (Sat 17 – Tue 20 April):</strong> April is peak season in Shimla, so book hotels early. Drive up on Saturday, spend Monday in Kufri or Mashobra, and climb to Jakhu on Tuesday morning. Our <a href="https://suzutravels.com/tours/beautiful-shimla-manali-tour-package-from-delhi/">Shimla Manali tour from Delhi</a> starts from ₹14,499 per person (6 days); add Manali if you take the 6-day break. See <a href="https://suzutravels.com/shimla-tourist-places/">Shimla tourist places</a>.</li>
<li><strong>Rajasthan Balaji circuit (2–3 days from Delhi or Jaipur):</strong> Mehandipur Balaji, <a href="https://suzutravels.com/pilgrimage-tours/khatu-shyam/">Khatu Shyam Ji</a> and Salasar Balaji by car, reaching Salasar for the Chaitra Purnima mela on the 20th — price on request, costed quote in 24 hours.</li>
<li><strong>Ayodhya and Varanasi (Ram Navami to Hanuman Jayanti):</strong> Ram Navami in Ayodhya on Thursday 15 April, then Sankat Mochan in Varanasi on the 20th. Our <a href="https://suzutravels.com/varanasi-tour-package/">Varanasi tour package with Prayagraj and Ayodhya</a> starts from ₹18,500 per person (6 days). Ayodhya will be very busy on Ram Navami — book early.</li>
</ul>

<h2>Honest notes</h2>
<ul>
<li>Dates above follow Drik Panchang; a temple may follow its own panchang, especially in the south. Confirm with the temple before booking.</li>
<li>Festival-day darshan at Salasar, Mehandipur and Hanuman Garhi can mean long queues; carry water and keep children close.</li>
<li>Some Rajasthan temples do not allow phones inside — check our guides.</li>
</ul>

<h2>Hanuman Jayanti 2027: FAQ</h2>
''' + "\n".join(f"<h3>{a}</h3>\n<p>{b}</p>" for a,b in faq) + f'''

<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>

{box('<p><strong>Plan your Hanuman Jayanti yatra.</strong> Suzu Travels (HP Tourism registered travel agent, <a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>) plans temple trips to Shimla, Rajasthan and Ayodhya–Varanasi — hotel, cab and guide, costed quote in 24 hours.</p>'+cta)}
'''
open('content.html','w').write(h)
print(len(h))
