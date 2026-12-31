import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Gwalior Fort timings. Please plan my trip for <dates>")
quote = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Gwalior"
lead = lambda h: f'''<div style="padding:18px 20px;border:1px solid #d9c38a;border-radius:12px;background:#fffaf0;margin:22px 0">
<p><strong>{h}</strong></p>
<p>Plan a Gwalior trip with Suzu — hotel + cab + guide, costed quote in 24 h. Add Orchha, Datia or Agra if you like.</p>
<p><a href="{quote}">Get a free Gwalior plan</a> &nbsp; <a href="{wa}">WhatsApp +91 70874 88961</a> &nbsp; <a href="tel:+917087488961">Call now</a></p>
</div>'''
faq = [
("What are Gwalior Fort timings?", "Gwalior Fort is open from 6 AM to 6 PM every day. The ASI booking portal sells it in two slots, 6 AM–12 PM and 12 PM–6 PM, and lists no weekly closed day. The evening light and sound show runs after the fort closes, from 6:30 PM in winter and 7:30 PM from March."),
("What is the Gwalior Fort ticket price?", "The online ASI fee is ₹20 for Indians and for SAARC and BIMSTEC citizens, and ₹250 for other foreign nationals. Children pay nothing on the portal (ASI lets under-15s in free). Counter rates can differ slightly from the online fee, so booking on asi.paygov.org.in is simplest."),
("Is Gwalior Fort open on Friday?", "Yes. The fort itself has no weekly holiday on the ASI portal, so it is open on Friday. Only the small ASI Archaeological Site Museum, Gwalior is shut on Fridays. If you also plan Agra, remember the Taj Mahal is closed every Friday, so Friday suits a Gwalior day."),
("What is the Gwalior Fort light and sound show timing and fee?", "MP Tourism runs the show in the fort complex. October to February: Hindi 6:30–7:05 PM and English 7:20–7:55 PM. March to September: Hindi 7:30–8:05 PM and English 8:20–8:55 PM. Tickets are ₹250 for Indian adults, ₹100 for Indian children, ₹700 and ₹350 for foreign adults and children."),
("How do I reach Gwalior Fort from Gwalior railway station?", "Gwalior Junction (GWL) is about 7 km from Man Singh Palace by road, roughly 15 minutes by auto or taxi. Gwalior airport is about 16 km away (25–30 minutes). From Delhi, fast trains such as the Shatabdi, Vande Bharat and Gatimaan reach Gwalior in about 3 hours."),
("How much time do I need at Gwalior Fort?", "Plan three to four hours for Man Singh Palace, Teli ka Mandir, the Sas-Bahu temples, Gurudwara Data Bandi Chhod and the rock-cut Jain statues on the Urvai side. Add an hour if you stay for the evening light and sound show, which starts soon after the fort closes in winter."),
("Can I visit Gwalior Fort as a day trip from Agra?", "Yes. Gwalior is about 120 km from Agra, around 2–2.5 hours by road, and the Gatimaan Express links Agra Cantt and Gwalior in the morning. A day trip covers the fort and Jai Vilas Palace; stay one night if you want the light and sound show or Orchha next day."),
]
faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q,a in faq)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
html = f'''<p><strong>Gwalior Fort is open every day from 6 AM to 6 PM, with no weekly closed day. The ASI ticket is ₹20 for Indians and SAARC/BIMSTEC visitors and ₹250 for other foreigners when booked online; children are free. The light and sound show runs after closing — 6:30 PM (Hindi) and 7:20 PM (English) from October to February, ₹250 for Indian adults.</strong></p>
<p><em>Last checked 1 January 2027 on the <a href="https://asi.paygov.org.in/asi-webapp/#/ticketbooking" rel="nofollow noopener" target="_blank">ASI ticket portal</a> (Bhopal circle) and <a href="https://www.mptourism.com/sound-light-show-in-madhya-pradesh.html" rel="nofollow noopener" target="_blank">MP Tourism's sound and light show page</a>.</em></p>
<div style="padding:18px 20px;border:1px solid #cfe3da;border-radius:12px;background:#f4faf7;margin:22px 0">
<p><strong>Quick answer</strong></p>
<ul>
<li><strong>Timings:</strong> 6 AM–6 PM daily (online slots 6 AM–12 PM and 12 PM–6 PM).</li>
<li><strong>Closed:</strong> no weekly holiday for the fort; the ASI site museum shuts on Fridays.</li>
<li><strong>Ticket (online):</strong> ₹20 Indian / SAARC / BIMSTEC · ₹250 foreigner · children ₹0.</li>
<li><strong>Light and sound show:</strong> Oct–Feb Hindi 6:30 PM, English 7:20 PM · Mar–Sep Hindi 7:30 PM, English 8:20 PM · ₹250 Indian adult.</li>
<li><strong>Nearest station:</strong> Gwalior Junction (GWL), about 7 km; Delhi to Gwalior about 3 hours by fast train.</li>
</ul>
</div>
{lead("Planning Gwalior, Orchha or Agra?")}
<h2>Gwalior Fort ticket price 2027</h2>
<p>The fort is a centrally protected monument run by the Archaeological Survey of India (ASI). These are the online adult fees shown on the ASI portal on 1 January 2027 for a visit date that day.</p>
<table>
<thead><tr><th>Ticket</th><th>Indian</th><th>SAARC / BIMSTEC</th><th>Foreign national</th><th>Child</th></tr></thead>
<tbody>
<tr><td>Gwalior Fort (ASI, code 10036)</td><td>₹20</td><td>₹20</td><td>₹250</td><td>₹0</td></tr>
<tr><td>Archaeological Site Museum, Gwalior (ASI)</td><td>₹5</td><td>₹5</td><td>₹5</td><td>₹0</td></tr>
<tr><td>Light and sound show (MP Tourism)</td><td>₹250 adult · ₹100 child</td><td>–</td><td>₹700 adult · ₹350 child</td><td>see left</td></tr>
</tbody>
</table>
<p>Source: <a href="https://asi.paygov.org.in/asi-webapp/#/ticketbooking" rel="nofollow noopener" target="_blank">asi.paygov.org.in</a> (Bhopal circle → Gwalior Fort; checked 1 Jan 2027) and <a href="https://www.mptourism.com/sound-light-show-in-madhya-pradesh.html" rel="nofollow noopener" target="_blank">MP Tourism</a> for the show.</p>
<ul>
<li>The portal lists one ticket for the fort. There is no separate online ticket for Man Singh Palace, Teli ka Mandir or the Sas-Bahu temples.</li>
<li>SAARC countries: Afghanistan, Bangladesh, Bhutan, Maldives, Nepal, Pakistan, Sri Lanka. BIMSTEC adds Myanmar and Thailand.</li>
<li>Counter (cash) rates can differ slightly from the online fee. A QR ticket on your phone saves the queue.</li>
<li>Gurudwara Data Bandi Chhod on the fort is a place of worship and is not part of the ASI ticket.</li>
<li>The Gujari Mahal museum at the foot of the fort and Jai Vilas Palace in Lashkar are run separately and have their own tickets.</li>
</ul>
<h2>Gwalior Fort timings and closed days</h2>
<table>
<thead><tr><th>What</th><th>Timing</th><th>Closed</th></tr></thead>
<tbody>
<tr><td>Gwalior Fort monuments</td><td>6:00 AM – 6:00 PM (slots 6–12 and 12–6)</td><td>No weekly holiday on the ASI portal</td></tr>
<tr><td>ASI Archaeological Site Museum, Gwalior</td><td>9:00 AM – 5:00 PM</td><td>Friday</td></tr>
<tr><td>Light and sound show, Oct–Feb</td><td>Hindi 6:30–7:05 PM · English 7:20–7:55 PM</td><td>–</td></tr>
<tr><td>Light and sound show, Mar–Sep</td><td>Hindi 7:30–8:05 PM · English 8:20–8:55 PM</td><td>–</td></tr>
</tbody>
</table>
<p>Special closures (VIP visits, elections or festivals) are posted on the ASI portal as blocked dates. None were listed on 1 January 2027.</p>
<h2>Best time to visit within the day</h2>
<ul>
<li><strong>6–9 AM:</strong> the gates open at 6, the plateau is quiet and the tiled east face of Man Singh Palace catches the morning sun. In December and January the first hour can be hazy or foggy.</li>
<li><strong>Late afternoon (3:30–6 PM):</strong> walk the Sas-Bahu temples and Teli ka Mandir in softer light, then stay on for the first light and sound show at 6:30 PM (winter).</li>
<li><strong>Avoid:</strong> midday from April to June, when the open sandstone plateau gets very hot. October to March is the comfortable season.</li>
</ul>
<h2>What to see inside Gwalior Fort</h2>
<table>
<thead><tr><th>Sight</th><th>What it is</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Man Singh Palace (Man Mandir)</td><td>Palace of Raja Man Singh Tomar (1486–1516) with blue and yellow tile work</td><td>1 hr</td></tr>
<tr><td>Teli ka Mandir</td><td>8th–9th-century temple, the tallest building on the fort</td><td>30 min</td></tr>
<tr><td>Sas-Bahu temples</td><td>Pair of richly carved 11th-century temples</td><td>30 min</td></tr>
<tr><td>Gurudwara Data Bandi Chhod</td><td>Marks the release of Guru Hargobind</td><td>30 min</td></tr>
<tr><td>Rock-cut Jain statues</td><td>Colossal 15th-century Tirthankara figures on the Urvai road</td><td>45 min</td></tr>
</tbody>
</table>
<p>For the rest of the city — Jai Vilas Palace, Tansen's tomb and day trips — see our <a href="https://suzutravels.com/places-to-visit-in-gwalior/">places to visit in Gwalior</a> guide. International travellers can read <a href="https://suzutravels.com/india-tours/gwalior/">Gwalior for foreign visitors</a>.</p>
<h2>How to reach Gwalior Fort</h2>
<table>
<thead><tr><th>From</th><th>Distance to Man Singh Palace</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Gwalior Junction (GWL)</td><td>about 7 km</td><td>15 min by auto or taxi</td></tr>
<tr><td>Gwalior airport</td><td>about 16 km</td><td>25–30 min</td></tr>
<tr><td>Datia</td><td>about 82 km</td><td>1 hr 10 min</td></tr>
<tr><td>Agra Fort</td><td>about 121 km</td><td>2–2.5 hrs</td></tr>
<tr><td>Orchha</td><td>about 125 km</td><td>1 hr 40 min</td></tr>
<tr><td>Delhi (Connaught Place)</td><td>about 322 km</td><td>4.5–5.5 hrs</td></tr>
</tbody>
</table>
<p>Road distances from OpenStreetMap routing (OSRM), checked 1 Jan 2027; real driving time depends on traffic and fog.</p>
<h3>Delhi to Gwalior by train (morning options)</h3>
<table>
<thead><tr><th>Train</th><th>From</th><th>Departs</th><th>Gwalior</th><th>Runs</th></tr></thead>
<tbody>
<tr><td>22470 Vande Bharat</td><td>Hazrat Nizamuddin</td><td>06:00</td><td>09:05</td><td>Not Monday</td></tr>
<tr><td>12002 Shatabdi</td><td>New Delhi</td><td>06:00</td><td>09:23</td><td>Daily</td></tr>
<tr><td>12280 Taj Express</td><td>Hazrat Nizamuddin</td><td>07:05</td><td>11:50</td><td>Daily</td></tr>
<tr><td>12050 Gatimaan Express</td><td>Hazrat Nizamuddin</td><td>08:10</td><td>11:07</td><td>Not Friday</td></tr>
<tr><td>20172 Vande Bharat</td><td>Hazrat Nizamuddin</td><td>14:40</td><td>17:38</td><td>Not Saturday</td></tr>
</tbody>
</table>
<p>Timings from the erail.in railway timetable, checked 1 Jan 2027. Book and re-check on IRCTC; fog in December–January can delay morning trains. More Delhi–Agra options are in our <a href="https://suzutravels.com/delhi-to-agra-train/">Delhi to Agra train</a> guide.</p>
<p><strong>At the fort:</strong> the motor road climbs from the Urvai side to the plateau; the old Gwalior Gate (Hathi Pol) approach on the east is a steep walk. A parking charge may apply — we did not find an official rate.</p>
<h2>Combine with other ASI monuments</h2>
<p>Gwalior sits between Agra and the Bundelkhand temples. Check <a href="https://suzutravels.com/agra-fort-timings/">Agra Fort timings and tickets</a> and the <a href="https://suzutravels.com/taj-mahal-tickets/">Taj Mahal ticket guide</a> (closed on Fridays) for the Agra end, and <a href="https://suzutravels.com/khajuraho-temple-timings/">Khajuraho temple timings</a> or <a href="https://suzutravels.com/sanchi-stupa-timings/">Sanchi Stupa timings</a> further into Madhya Pradesh.</p>
<h2>Gwalior Fort: FAQ</h2>
{faq_html}
{lead("Want Gwalior planned for you?")}
<p><small>Photo: Gwalior Fort, Pkv171095, CC BY-SA 4.0, via Wikimedia Commons. Suzu Travels is an HP Tourism registered travel agent (Reg. No. DTO-MND-11-243/2022, <a href="https://suzutravels.com/certificates/">certificates</a>), based in Ghumarwin, Himachal Pradesh. Fees and timings change — confirm on the official ASI portal before you travel.</small></p>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
open('gwalior-fort-timings.html','w').write(html)
import re
txt=re.sub(r'<[^>]+>',' ',html.split('<script')[0]); print(len(txt.split()),'words', len(html),'chars')
for w in ['24/7','24x7','guaranteed','No.1','most trusted','verified','vetted']:
    if w.lower() in html.lower(): print('BANNED',w)
for q,a in faq: print(len(a.split()), q)
