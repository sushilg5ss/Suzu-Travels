import json, urllib.parse, hashlib
Q="https://suzutravels.com/himachal-tour-packages-quote/?dest=Puri%20Konark"
WA="https://wa.me/917087488961?text="+urllib.parse.quote("Hi Suzu Travels, I read your guide on Chandrabhaga Beach. Please plan my Puri–Konark trip for <dates>")
def lead(h):
    return f'''<div style="padding:18px 20px;border:1px solid #d8c27a;border-radius:12px;background:#fffaf0;margin:24px 0">
<p><strong>{h}</strong> Tell us your dates and starting city. We plan the train or flight to Bhubaneswar or Puri, a car with driver along Marine Drive, a hotel in Puri or Konark and a sunrise slot at Chandrabhaga. Price on request — costed quote in 24 hours.</p>
<p><a href="{WA}">WhatsApp +91 70874 88961</a> <a href="{Q}">Get a costed quote in 24 hours</a> <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''
faq=[
("Where is Chandrabhaga Beach?","Chandrabhaga Beach is on the Bay of Bengal in Puri district, Odisha, about 3 km east of the Konark Sun Temple and about 30 km north-east of Puri town along the Puri–Konark Marine Drive. Bhubaneswar, the nearest airport and big railway hub, is roughly 65–80 km away by road, about 1.5 to 2 hours."),
("What time is sunrise at Chandrabhaga Beach?","Sunrise at Chandrabhaga is about 6:13 am in mid-December, 6:23 am in mid-January and 6:15 am in mid-February, and as early as about 5:06 am in mid-June (calculated for Konark, IST). Reach the sand 20–30 minutes earlier; the sky starts to colour well before the sun clears the sea."),
("Is it safe to swim at Chandrabhaga Beach?","Treat it as a beach for walking and watching, not swimming. The open Bay of Bengal surf here can be strong, and lifeguard cover is not something we could confirm for every stretch. Paddle only near other people, never after dark or after drinking, and stay out of the sea when the IMD issues a rough-sea or cyclone warning."),
("Is Chandrabhaga a Blue Flag beach?","In June 2018 the Times of India reported Chandrabhaga as India's first beach to get a Blue Flag tag after a central clean-up programme. The Blue Flag beach in Odisha that holds the international FEE certificate is Puri's Golden Beach, awarded on 11 October 2020. Check the current Blue Flag list before quoting either."),
("When is Magha Saptami at Chandrabhaga in 2027?","Magha Saptami, the big sunrise bathing day at Chandrabhaga, falls on Saturday 13 February 2027 by the panchang. Pilgrims arrive the night before, take a dip at dawn and offer prayers to the Sun God. Expect very heavy crowds and traffic on Marine Drive, so book rooms in Puri or Konark early."),
("What is the best time to visit Chandrabhaga Beach?","October to March is the most comfortable season. December brings the International Sand Art Festival (1–5 December in 2026) and Konark Festival, and February brings Magha Saptami. April to June is hot and humid, and June to September is the monsoon, with rough seas and occasional cyclone alerts."),
("Can I do Chandrabhaga, Konark and Puri in one day?","Yes. Start at Chandrabhaga for sunrise, see the Konark Sun Temple from opening, then drive about 35 km down Marine Drive to Puri for the afternoon and Golden Beach at sunset. Jagannath Temple darshan needs extra time, so stay a night in Puri if darshan is part of the plan."),
]
faq_html="".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q,a in faq)
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
sun=[("January","6:23 am","5:26 pm"),("February","6:15 am","5:44 pm"),("March","5:55 am","5:55 pm"),("April","5:28 am","6:03 pm"),("May","5:10 am","6:14 pm"),("June","5:06 am","6:25 pm"),("July","5:14 am","6:28 pm"),("August","5:26 am","6:15 pm"),("September","5:33 am","5:49 pm"),("October","5:40 am","5:23 pm"),("November","5:54 am","5:07 pm"),("December","6:13 am","5:09 pm")]
sunrows="".join(f"<tr><td>{m}</td><td>{r}</td><td>{s}</td></tr>" for m,r,s in sun)
T='style="width:100%;border-collapse:collapse"'
html=f'''<p><strong>Chandrabhaga Beach is a wide, quiet stretch of sand on the Bay of Bengal about 3 km east of the Konark Sun Temple and about 30 km from Puri in Odisha. Go for sunrise: about 6:13 am in December and 6:23 am in January. There is no entry fee. October to March is the best season, and Magha Saptami falls on 13 February 2027.</strong></p>

<div style="padding:18px 20px;border:1px solid #cfe3d8;border-radius:12px;background:#f4faf6;margin:20px 0">
<p><strong>Quick answer (checked Dec 2026)</strong></p>
<ul>
<li><strong>Where:</strong> Puri district, Odisha, ~3 km east of the Konark Sun Temple, ~30 km from Puri on Marine Drive.</li>
<li><strong>Sunrise:</strong> ~6:13 am mid-December, ~6:23 am mid-January, ~6:15 am mid-February (calculated for Konark, IST).</li>
<li><strong>Entry:</strong> open beach, no ticket.</li>
<li><strong>Best months:</strong> October to March. Avoid June–September seas.</li>
<li><strong>Big dates:</strong> International Sand Art Festival (1–5 Dec in 2026) · Magha Saptami, Sat 13 Feb 2027.</li>
<li><strong>Swimming:</strong> not advised; strong open-sea surf.</li>
<li><strong>Pair with:</strong> <a href="https://suzutravels.com/konark-sun-temple/">Konark Sun Temple timings and tickets</a> and a night in Puri.</li>
</ul>
</div>

{lead("Planning Puri and Konark this winter?")}

<h2>Chandrabhaga Beach at a glance</h2>
<p>Chandrabhaga is the beach that belongs to Konark. Most people reach it in a few minutes from the Sun Temple, walk out onto the sand and wait for the sun to come up out of the sea, the same sunrise the temple was built to face. The beach is long, flat and less crowded than the beaches in Puri town, with low dunes and shrubs behind the sand and a lighthouse close by.</p>
<table {T}><tbody>
<tr><th>What</th><th>Details</th></tr>
<tr><td>State / district</td><td>Odisha / Puri district</td></tr>
<tr><td>Location</td><td>About 3 km east of the Konark Sun Temple</td></tr>
<tr><td>From Puri</td><td>About 30 km by the Puri–Konark Marine Drive (35–45 min)</td></tr>
<tr><td>From Bhubaneswar</td><td>About 65–80 km by road depending on route (1.5–2 hrs)</td></tr>
<tr><td>Entry fee</td><td>None — it is an open public beach</td></tr>
<tr><td>Time needed</td><td>1–2 hours (sunrise walk), longer during festivals</td></tr>
<tr><td>Best season</td><td>October to March</td></tr>
<tr><td>Known for</td><td>Sunrise, Magha Saptami bathing, International Sand Art Festival</td></tr>
</tbody></table>
<p><em>Sources: Wikipedia (Chandrabhaga Beach, Konark Beach), citing Odisha Tourism and the Puri district administration; road times from a route planner, checked Dec 2026.</em></p>

<h2>Sunrise and sunset times at Chandrabhaga, by month</h2>
<p>Sunrise is the reason to come. The times below are calculated for Konark on the 15th of each month (IST). Real sunrise over the sea can look a few minutes later on a hazy morning.</p>
<table {T}><tbody>
<tr><th>Month</th><th>Sunrise</th><th>Sunset</th></tr>
{sunrows}
</tbody></table>
<p><strong>Tip:</strong> leave your Konark or Puri hotel 45–60 minutes before sunrise in winter. From Puri, that means a 5:15 am start in December. Winter mornings can be misty, so a clear sunrise is likely, not certain.</p>

<h2>The story of Chandrabhaga</h2>
<p>The beach takes its name from the Chandrabhaga river, whose old mouth here is now a shallow pool or a dry bed. Two stories are told about it. In one, Samba, the son of Krishna, was cured of leprosy and worshipped the Sun God at the river mouth; the place was long believed to heal. In the other, Chandrabhaga, a sage's daughter, fled the Sun God and jumped into the river to protect herself, and the river kept her name. Both stories tie the beach to the Sun Temple next door, and both are why people still come to bathe here at sunrise.</p>

<h2>Festivals at Chandrabhaga Beach</h2>
<table {T}><tbody>
<tr><th>Event</th><th>When</th><th>What happens</th></tr>
<tr><td>International Sand Art Festival</td><td>1–5 December (2026 edition, the 16th)</td><td>Sand sculptors from India and abroad build large works on the beach; 130–141 artists were reported in 2026. Held alongside the Konark Festival.</td></tr>
<tr><td>Magha Saptami (Chandrabhaga Mela)</td><td>Saturday 13 February 2027 (by the panchang)</td><td>Holy dip at dawn on the seventh day of the bright half of Magha, prayers to the Sun God, very large crowds.</td></tr>
</tbody></table>
<p><em>Sources: DD India (1 Dec 2026), GKToday (3 Dec 2026), Incredible India festival page; Magha Saptami date from the Hindu panchang. Festival dates are set each year by Odisha Tourism, so check before you book.</em></p>
<p>Visiting for Magha Saptami? Plan a room in Puri or Konark weeks ahead, start before 4 am and expect police traffic diversions on Marine Drive. Families with small children or elderly parents may prefer to visit a day after.</p>

<h2>Is Chandrabhaga a Blue Flag beach?</h2>
<p>You will see the claim often, so here is what the record shows. In June 2018 the Times of India reported Chandrabhaga as India's first beach to get a Blue Flag tag after a central clean-up programme. The Blue Flag beach in Odisha that holds the international certificate from the Foundation for Environmental Education is <strong>Golden Beach in Puri</strong>, awarded on 11 October 2020. If a clean, managed beach with facilities matters most, spend your beach time at Golden Beach; come to Chandrabhaga for the sunrise and the space.</p>

<h2>Honest notes before you go</h2>
<ul>
<li><strong>Swimming:</strong> this is open Bay of Bengal surf. Paddle only where other people are, never after dark, and stay out when the IMD issues a rough-sea or cyclone warning (most often June to November).</li>
<li><strong>Cleanliness:</strong> it varies by stretch and by season. Away from the main access point you may find litter and seaweed, as in our photo above.</li>
<li><strong>Facilities:</strong> tea, coconut and snack stalls sit near the main access road; toilets and changing rooms are limited. Carry water and cash.</li>
<li><strong>Heat:</strong> from April to June the sand is very hot by 9 am. Go at sunrise or late afternoon.</li>
<li><strong>Offshore:</strong> a living coral reef, the Chandrabhaga reef, lies off this coast — you will not see it from the beach.</li>
</ul>

<h2>How to reach Chandrabhaga Beach</h2>
<table {T}><tbody>
<tr><th>From</th><th>Distance</th><th>Time</th><th>How</th></tr>
<tr><td>Konark Sun Temple</td><td>~3 km</td><td>5–10 min</td><td>Auto, cycle or car</td></tr>
<tr><td>Puri (town / railway station)</td><td>~30 km</td><td>35–45 min</td><td>Car or bus on Marine Drive</td></tr>
<tr><td>Bhubaneswar airport / railway station</td><td>~65–80 km</td><td>1.5–2 hrs</td><td>Car via Pipili, or via Puri</td></tr>
</tbody></table>
<ul>
<li><strong>By air:</strong> Biju Patnaik International Airport, Bhubaneswar, is the nearest airport.</li>
<li><strong>By train:</strong> Puri and Bhubaneswar are the nearest big stations; Konark has no station.</li>
<li><strong>By road:</strong> Odisha state buses and shared vehicles run Puri–Konark. A car with driver is easiest for a 5 am sunrise start.</li>
</ul>

<h2>A simple day plan: Chandrabhaga, Konark and Puri</h2>
<table {T}><tbody>
<tr><th>Time</th><th>Plan</th></tr>
<tr><td>5:15 am</td><td>Leave Puri (December–January)</td></tr>
<tr><td>6:15 am</td><td>Sunrise at Chandrabhaga Beach</td></tr>
<tr><td>7:30 am</td><td>Breakfast near Konark</td></tr>
<tr><td>8:00–10:30 am</td><td>Konark Sun Temple in soft morning light (see <a href="https://suzutravels.com/konark-sun-temple/">timings and ticket price</a>)</td></tr>
<tr><td>Midday</td><td>Marine Drive back towards Puri, quiet beach stops on the way</td></tr>
<tr><td>Afternoon</td><td>Puri sights from our <a href="https://suzutravels.com/places-to-visit-in-puri/">places to visit in Puri guide</a></td></tr>
<tr><td>Sunset</td><td>Golden Beach, Puri</td></tr>
</tbody></table>
<p>Want darshan too? Read our <a href="https://suzutravels.com/pilgrimage-tours/jagannath-puri/">Jagannath Puri temple guide</a> for rules and timings, and keep a separate morning for it. Looking for more winter ideas across India? See <a href="https://suzutravels.com/best-places-to-visit-in-december-in-india/">best places to visit in December</a> and the <a href="https://suzutravels.com/india-festival-calendar-2027/">India festival calendar 2027</a>.</p>

<h2>Frequently asked questions</h2>
{faq_html}
{lead("Want sunrise at Chandrabhaga without the 4 am stress?")}
<p><em>Photo: Chandrabhaga Beach by Sidsahu, CC BY-SA 4.0, via Wikimedia Commons. Facts checked December 2026. Suzu Travels is an HP Tourism registered travel agent, Reg. No. DTO-MND-11-243/2022 (<a href="https://suzutravels.com/certificates/">certificates</a>).</em></p>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
'''
open('chandrabhaga.html','w').write(html)
import re
words=len(re.sub(r'<script.*?</script>','',re.sub(r'<[^>]+>',' ',html),flags=re.S).split())
print(words, hashlib.sha256(html.encode()).hexdigest(), len(html.encode()))
for w in ["24/7","24x7","guaranteed","most trusted","No.1","verified","vetted"]:
    if w.lower() in html.lower(): print("BANNED",w)
