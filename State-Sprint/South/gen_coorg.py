import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on places to visit in Coorg. Please plan my trip for <dates>")
quote = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Coorg"
def cta(lead):
    return f'''<div style="padding:18px;border:1px solid #d9c27a;border-radius:10px;background:#fffaf0;margin:24px 0">
<p><strong>{lead}</strong></p>
<p><a href="{quote}">Get a costed Coorg quote in 24 hours</a> | <a href="{wa}">WhatsApp us</a> | <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''
faqs = [
("What are the best places to visit in Coorg?","The must-see places are Raja's Seat and Madikeri Fort in town, Abbey Falls, Talacauvery and Bhagamandala to the west, the Namdroling Golden Temple at Bylakuppe and Cauvery Nisargadhama near Kushalnagar, and Mandalpatti for sunrise views. Add Iruppu Falls and Nagarahole if you have a third day and are heading south towards Kerala."),
("How many days are enough for Coorg?","Two full days cover Madikeri, Abbey Falls, Talacauvery and the Kushalnagar side (Golden Temple, Nisargadhama, Dubare). A third day lets you do Mandalpatti at sunrise plus Iruppu Falls or a coffee estate walk. From Bengaluru, a 3-day / 2-night trip is the usual minimum because the drive is about five to six hours each way."),
("Is Dubare Elephant Camp open in 2026?","Yes. Dubare reopened on 20 September 2026 after a four-month closure that followed an accident in May 2026. The new rules allow only a guided walk-through in batches in the morning (about 9:30 to 11:30 am at first). Elephant bathing, feeding and touching are not allowed. Check the timing locally before you go, as the forest department may extend it."),
("Can I drive my own car to Mandalpatti?","No. Private cars are stopped short of the top; visitors go up in local yellow-board four-wheel-drive jeeps that start from the Madikeri side. Fares and forest entry are fixed locally and change, so agree the jeep fare before you set off. Carrying plastic is controlled, and the road is rough, so it is not suitable for people with back problems."),
("What is the best time to visit Coorg?","October to March is the best time for sightseeing: dry roads, clear views and cool nights. December and January are the coolest and busiest months, with Christmas, New Year and long weekends filling homestays early. Waterfalls are fullest from July to September, but heavy monsoon rain can close trails and some activities."),
("How do I reach Coorg from Bengaluru?","By road via Mysuru and Kushalnagar: Madikeri is about 264 km from Bengaluru, roughly five to six hours by car. KSRTC buses run from Bengaluru and Mysuru to Madikeri. The nearest big airport is Mangaluru (about 136 km); Coorg has no railway station, so most rail travellers get off at Mysuru and continue by road."),
]
faq_html = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q,a in faqs)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
body = f'''<p><strong>The best places to visit in Coorg (Kodagu) are Raja's Seat, Madikeri Fort, Abbey Falls, Talacauvery and Bhagamandala, the Namdroling Golden Temple at Bylakuppe, Cauvery Nisargadhama, Dubare, Mandalpatti and Iruppu Falls. Base yourself in Madikeri, give it 2–3 days, and visit between October and March for dry roads and cool weather.</strong></p>

<div style="padding:16px;border:1px solid #cfe3d6;border-radius:10px;background:#f4faf6;margin:20px 0">
<p><strong>Quick answer</strong></p>
<ul>
<li><strong>Where:</strong> Kodagu district, Karnataka. Main town Madikeri (also called Mercara).</li>
<li><strong>Top 5 if you are short of time:</strong> Raja's Seat (sunset), Abbey Falls, Talacauvery, Golden Temple Bylakuppe, Mandalpatti (sunrise).</li>
<li><strong>Days needed:</strong> 2 full days; 3 with Iruppu Falls or Nagarahole.</li>
<li><strong>Best season:</strong> October–March. December–January = coolest and busiest.</li>
<li><strong>From Bengaluru:</strong> about 264 km by road via Mysuru, 5–6 hours.</li>
<li><strong>2026 changes:</strong> Dubare elephant camp = walk-through only (no bathing/feeding); Mandalpatti = local 4WD jeeps only.</li>
</ul>
</div>

{cta("Planning Coorg for December, New Year or a long weekend? Tell us your dates and city — we send a day-wise plan with car and stay options.")}

<h2>Coorg at a glance: 12 places and how they group</h2>
<p>Coorg's sights fall into three clusters around Madikeri. Plan one cluster per half-day and you will not waste time doubling back on the hill roads.</p>
<table>
<thead><tr><th>Place</th><th>Cluster</th><th>Distance from Madikeri (approx.)</th><th>Typical timing*</th><th>Time needed</th></tr></thead>
<tbody>
<tr><td>Raja's Seat</td><td>Madikeri town</td><td>1.5 km</td><td>9 am–8 pm; musical fountain around 7 pm</td><td>45 min</td></tr>
<tr><td>Madikeri Fort &amp; Omkareshwara Temple</td><td>Madikeri town</td><td>In town</td><td>Temple 6:30 am–12 pm, 5–8 pm</td><td>1 hr</td></tr>
<tr><td>Abbey Falls</td><td>Madikeri town</td><td>8 km</td><td>9 am–5 pm</td><td>1–1.5 hr</td></tr>
<tr><td>Mandalpatti viewpoint</td><td>North of Madikeri</td><td>Jeep track off the Madikeri side</td><td>Best at sunrise</td><td>2.5–3 hr incl. jeep</td></tr>
<tr><td>Bhagamandala (Triveni Sangama)</td><td>West</td><td>36 km</td><td>6 am–6 pm</td><td>45 min</td></tr>
<tr><td>Talacauvery (source of the Kaveri, 1,276 m)</td><td>West</td><td>44 km (9 km beyond Bhagamandala)</td><td>6 am–6 pm</td><td>1–2 hr</td></tr>
<tr><td>Namdroling Golden Temple, Bylakuppe</td><td>East (Kushalnagar)</td><td>34 km</td><td>9 am–6 pm</td><td>1 hr</td></tr>
<tr><td>Cauvery Nisargadhama</td><td>East (Kushalnagar)</td><td>29 km</td><td>9 am–5 pm</td><td>1 hr</td></tr>
<tr><td>Dubare Elephant Camp</td><td>East (Kushalnagar)</td><td>about 29 km by road</td><td>Morning batches, about 9:30–11:30 am (since Sep 2026)</td><td>1.5 hr</td></tr>
<tr><td>Iruppu Falls</td><td>South (Brahmagiri)</td><td>75 km</td><td>8 am–6 pm</td><td>1–2 hr</td></tr>
<tr><td>Nagarahole National Park</td><td>South</td><td>about 88 km</td><td>Safari slots morning and afternoon</td><td>Half day</td></tr>
<tr><td>Coffee estate walk</td><td>Anywhere</td><td>Most homestays are on estates</td><td>Daytime</td><td>1–2 hr</td></tr>
</tbody>
</table>
<p><em>*Timings and distances checked Dec 2026 from neutral travel references and local news; small entry fees are charged at most spots and change often, so we do not print them — carry cash/UPI and confirm at the gate.</em></p>

<h2>Madikeri town: Raja's Seat, the fort and Abbey Falls</h2>
<h3>1. Raja's Seat</h3>
<p>A garden on the edge of a ridge where the Kodava kings are said to have watched the sunset. On a clear evening you look out over layer after layer of valleys and coffee country. It is 1.5 km from the bus stand, so it is the natural first or last stop of any day. Come 30–40 minutes before sunset; the small musical fountain runs in the evening (around 7 pm). Weekends are crowded and parking on the narrow lanes is slow — walk if your stay is in town.</p>
<h3>2. Madikeri Fort and Omkareshwara Temple</h3>
<p>The fort in the centre of town houses government offices and a small museum area, so expect a short, quiet visit rather than ramparts to explore. A few minutes away, the Omkareshwara Temple is unusual for South India — its domes and minarets look more Indo-Islamic than Dravidian, and it has a water tank with fish in front. Dress modestly; the temple closes in the afternoon.</p>
<h3>3. Abbey Falls</h3>
<p>About 8 km from Madikeri, reached through private coffee and spice estates, then a short walk down steps to a viewing point and a hanging bridge facing the falls. It is fullest July–October; in December–February the flow is smaller but still pretty, and the path is dry. Swimming is not allowed and the rocks are slippery — keep children close.</p>

{cta("Want Raja's Seat at sunset and Mandalpatti at sunrise without driving the hill roads yourself? We arrange a local car and driver for your Coorg days.")}

<h2>West of Madikeri: Bhagamandala and Talacauvery</h2>
<h3>4. Bhagamandala</h3>
<p>36 km west of Madikeri, Bhagamandala is where the Kaveri meets the Kannike and the hidden Sujyoti — the Triveni Sangama. Pilgrims take a dip at the sangama before visiting the Bhagandeshwara temple, which has Kerala-style sloping roofs.</p>
<h3>5. Talacauvery</h3>
<p>Nine km further up, at 1,276 m on the Brahmagiri hills, is the spot revered as the source of the Kaveri. A small kundike (tank) marks the source, and steps behind the temple lead to a viewpoint over the Western Ghats — on a clear winter morning you can see a long way towards Kerala. The site is crowded around Tula Sankramana (mid-October), when devotees gather to see the sacred spring rise. Mornings are clearer than afternoons in December–February; carry a light jacket, it is windy at the top.</p>

<h2>East towards Kushalnagar: Golden Temple, Nisargadhama, Dubare</h2>
<p>This side is lower, warmer and an easy half-day on the way in or out of Coorg (it is on the Mysuru road).</p>
<h3>6. Namdroling Monastery (Golden Temple), Bylakuppe</h3>
<p>Bylakuppe is one of the largest Tibetan settlements in India, 5 km from Kushalnagar and about 34 km from Madikeri. The main prayer hall of Namdroling has three tall gilded statues — Padmasambhava, the Buddha and Amitayus — and colourful murals. Remove shoes inside, keep voices low, and ask before photographing monks. The settlement's cafés serve momos and thukpa; a good lunch stop.</p>
<h3>7. Cauvery Nisargadhama</h3>
<p>A forested river island 3 km from Kushalnagar, reached by a hanging bridge. Bamboo groves, a deer enclosure and walking paths make it an easy, shaded hour — popular with families. River access is restricted; follow the signs.</p>
<h3>8. Dubare Elephant Camp — read this before you go (2026 rules)</h3>
<p>Dubare, on the Kaveri about 15 km from Kushalnagar, was for years known for elephant bathing and feeding. That has changed. After a visitor died during a bathing session on 18 May 2026, the camp closed for about four months and reopened on <strong>20 September 2026</strong> under a new state SOP: visitors walk through with a camp guide in timed batches, in the morning only (about 9:30–11:30 am at first), and <strong>there is no bathing, feeding or touching of elephants</strong>. Older blogs that list elephant rides and bathing are out of date. Many visitors now combine a short Dubare stop with Nisargadhama and the Golden Temple. <em>(Checked Dec 2026: CoffeeLand News, 25 Sep 2026.)</em></p>

<h2>North: Mandalpatti viewpoint</h2>
<h3>9. Mandalpatti</h3>
<p>A grassy hilltop on the edge of the Pushpagiri forest with wide views over shola forest and valleys — best at sunrise, when clouds sit below you. The last stretch is a rough jeep track: private cars are not allowed to the top, and visitors hire local <strong>yellow-board 4WD jeeps</strong> on the Madikeri side. The forest department controls entry and bans carrying plastic beyond the gate. Jeep fares are set locally and have been a source of complaints, so agree the price (and waiting time) before you start. Skip it if anyone in your group has back or neck problems — the ride is bumpy.</p>

<h2>South Kodagu: Iruppu Falls, Nagarahole and coffee country</h2>
<h3>10. Iruppu Falls</h3>
<p>On the Brahmagiri range near Kutta, about 75 km from Madikeri and 48 km from Virajpet. A forest walk of under a kilometre leads to a two-step waterfall with the Rameshwara temple at its foot; it is busy during Shivaratri. It makes most sense if you are continuing south to Wayanad or Kerala.</p>
<h3>11. Nagarahole</h3>
<p>Nagarahole (Rajiv Gandhi National Park) lies about 20 km from Iruppu. Safaris in Karnataka's tiger reserves were suspended from November 2025, restarted in phases in February 2026, and in May 2026 the state decided to phase out open-top jeeps in favour of enclosed buses. Book only through the official forest department channel, carry photo ID, and treat any sighting as a bonus. We do not quote safari fees here because they have changed twice in two years.</p>
<h3>12. A coffee estate walk</h3>
<p>Coorg is India's largest coffee-growing district, and December–February is harvest time, when you may see robusta and arabica cherries being picked and dried in the yards. Most homestays sit on working estates and will walk you round; ask your host. Buy coffee from estate outlets or the Madikeri market rather than roadside stalls.</p>

<h2>2-day and 3-day Coorg plan (from Bengaluru)</h2>
<table>
<thead><tr><th>Day</th><th>Plan</th><th>Overnight</th></tr></thead>
<tbody>
<tr><td>Day 1</td><td>Leave Bengaluru 6 am → Mysuru road → Bylakuppe Golden Temple (lunch in the settlement) → Cauvery Nisargadhama → Madikeri by 5 pm → Raja's Seat sunset</td><td>Madikeri / nearby estate</td></tr>
<tr><td>Day 2</td><td>Early jeep to Mandalpatti (sunrise) → breakfast → Abbey Falls → afternoon Bhagamandala and Talacauvery → back for dinner in Madikeri</td><td>Madikeri</td></tr>
<tr><td>Day 3 (option A)</td><td>Morning Dubare walk-through (batch timing) → Omkareshwara Temple on the way out → Bengaluru by night</td><td>—</td></tr>
<tr><td>Day 3 (option B)</td><td>South to Iruppu Falls → continue to Wayanad or Mysuru</td><td>Wayanad / Mysuru</td></tr>
</tbody>
</table>
<p>Coorg pairs well with <a href="https://suzutravels.com/wayanad-tourist-places/">Wayanad tourist places</a> (about 88 km from Madikeri) or with Mysuru — see our <a href="https://suzutravels.com/mysore-dasara-2026-dates-tickets-and-schedule/">Mysore Dasara guide</a> for the city. Heading on to the Nilgiris? Ooty is about 153 km away; read <a href="https://suzutravels.com/ooty-in-december/">Ooty in December</a>. For a longer South India holiday, our <a href="https://suzutravels.com/kerala-in-january/">Kerala in January</a> plan picks up from Wayanad.</p>

<h2>Coorg in December–February: what to expect</h2>
<ul>
<li><strong>Weather:</strong> dry, sunny days and cool nights; early mornings are misty on the hills. Carry a light jacket or fleece.</li>
<li><strong>Crowds:</strong> Christmas, New Year, Pongal/Sankranti and Republic Day weekends sell out homestays early. Book 3–4 weeks ahead for those dates.</li>
<li><strong>Falls:</strong> lower flow than in monsoon, but safer paths.</li>
<li><strong>Coffee harvest:</strong> estates are busy — a good time for a plantation walk.</li>
</ul>

<h2>How to reach Coorg</h2>
<table>
<thead><tr><th>From</th><th>Mode</th><th>Distance / note</th></tr></thead>
<tbody>
<tr><td>Bengaluru</td><td>Car / KSRTC bus</td><td>About 264 km via Mysuru and Kushalnagar, 5–6 hours</td></tr>
<tr><td>Mysuru</td><td>Car / bus</td><td>About 120 km via Bylakuppe (Bylakuppe–Mysuru 87 km + Bylakuppe–Madikeri 34 km)</td></tr>
<tr><td>Mangaluru (airport)</td><td>Car</td><td>About 136 km, ghat section</td></tr>
<tr><td>Train</td><td>—</td><td>Coorg has no railway station; most travellers take a train to Mysuru and continue by road</td></tr>
</tbody>
</table>
<p>Hill roads in Kodagu are narrow and wet in early mornings; avoid driving after dark if you are new to ghat roads. Many visitors prefer a car with a local driver for the sightseeing days.</p>

<h2>Honest notes</h2>
<ul>
<li>"Coorg" is a district, not one town — places are spread out, and 3–4 hours of every day go in driving.</li>
<li>Elephant bathing at Dubare is no longer possible (2026 rules). Don't book anyone who promises it.</li>
<li>Entry fees, jeep fares and safari rules change often here; we only print what we could check this month.</li>
<li>Suzu Travels is a Himachal-based, HP Tourism registered travel agent (<a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>). For Coorg we plan the route, car and stays on request — there is no fixed Coorg package price; you get a costed quote within 24 hours.</li>
</ul>

<h2>Frequently asked questions</h2>
{faq_html}
{cta("Ready to plan Coorg? Share your dates, city and group size — costed quote in 24 hours.")}
<p>Photo: Abbey Falls, Madikeri — Nikhil$051994, Wikimedia Commons, CC BY-SA 4.0.</p>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=True)}</script>
'''
open("coorg-tourist-places.html","w").write(body)
import re
print(len(re.sub('<[^>]+>',' ',body).split()), "words;", "backslash" if "\\" in body else "no backslash")
