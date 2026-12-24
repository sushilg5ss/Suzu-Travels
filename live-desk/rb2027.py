import json, urllib.parse
WA="https://wa.me/917087488961?text="+urllib.parse.quote("Hi Suzu Travels, I read your guide on Raksha Bandhan 2027. Please plan my trip for <dates>")
Q="https://suzutravels.com/himachal-tour-packages-quote/?dest=Raksha%20Bandhan%202027"
DR="https://www.drikpanchang.com/festivals/raksha-bandhan/raksha-bandhan-date-time.html?year=2027"
DJ="https://www.drikpanchang.com/dashavatara/lord-krishna/events/dahi-handi-date-time.html?year=2027"
DOPT="https://www.gconnect.in/gc22/wp-content/uploads/2026/07/Holiday-list-2027.pdf"
def lead(top=True):
    return f'''<div style="padding:18px 20px;border:1px solid #e8d9a8;border-radius:12px;background:#fffaf0;margin:18px 0">
<p style="margin-top:0"><strong>{"Plan a Raksha Bandhan long-weekend trip with Suzu — hotel + cab + guide, costed quote in 24 hours." if top else "Going home for Rakhi, or taking the family away for the long weekend? Suzu plans it end to end."}</strong> {"Ladakh or Spiti in the rain shadow, Mathura–Vrindavan for Janmashtami, or a short family break near your city — tell us your dates, group size and starting city." if top else "Tell us your dates and starting city; we send a costed plan (hotel, cab, guide) within 24 hours. Price on request."}</p>
<p style="margin-bottom:0"><a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a> &nbsp; <a href="{Q}">Get a costed quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''
faq=[
("When is Raksha Bandhan in 2027?","Raksha Bandhan 2027 is on Tuesday, 17 August 2027. It falls on Shravan Purnima, the full-moon day of Shravan. Drik Panchang gives this date for New Delhi, and the central government's 2027 holiday list (DoPT) also lists Raksha Bandhan on 17 August, as a restricted holiday."),
("What is the time to tie rakhi on Raksha Bandhan 2027?","Drik Panchang gives the Raksha Bandhan thread ceremony time as 5:51 AM to 12:58 PM on Tuesday, 17 August 2027 in New Delhi, a window of about 7 hours. Bhadra ends before sunrise that day, so the whole morning is free of Bhadra. Purnima tithi ends at 12:58 PM. Times shift by a few minutes in other cities."),
("Is there Bhadra on Raksha Bandhan 2027?","No Bhadra affects the rakhi time in 2027. Drik Panchang notes that Bhadra is over before sunrise on 17 August 2027. Purnima tithi starts at 10:28 AM on 16 August and ends at 12:58 PM on 17 August, so families tie rakhi in the morning of the 17th, before 12:58 PM in Delhi."),
("Is Raksha Bandhan 2027 a holiday?","For central government offices Raksha Bandhan (Tuesday, 17 August 2027) is a restricted holiday in the DoPT list, not a gazetted one, so offices and banks run unless your state declares a holiday. Independence Day on Sunday 15 August and Janmashtami on Wednesday 25 August are gazetted holidays. Check your state government's 2027 list."),
("Raksha Bandhan 2027 kab hai?","Raksha Bandhan 2027 mangalvar, 17 August ko hai. Delhi mein rakhi baandhne ka shubh samay subah 5:51 se dopahar 12:58 baje tak hai (Drik Panchang). Bhadra suryoday se pehle khatam ho jaati hai, isliye poori subah rakhi baandh sakte hain. Purnima 16 August subah 10:28 se 17 August dopahar 12:58 tak hai."),
("How can I make a long weekend of Raksha Bandhan 2027?","Independence Day is Sunday 15 August and Raksha Bandhan is Tuesday 17 August 2027. Take Monday 16 August off and you get four days, Saturday 14 to Tuesday 17 August. Janmashtami follows on Wednesday 25 August, so a second short break is possible the next week. Book trains as soon as reservations open, about 60 days ahead."),
("When is Janmashtami 2027, after Raksha Bandhan?","Krishna Janmashtami 2027 is on Wednesday, 25 August, eight days after Raksha Bandhan. Ashtami tithi runs from 8:24 PM on 24 August to 7:19 PM on 25 August (Drik Panchang, New Delhi); ISKCON also marks it on 25 August. Dahi Handi is on Thursday, 26 August. Janmashtami is a gazetted central holiday on the DoPT list."),
]
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
faqhtml="\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q,a in faq)
html=f'''<p><strong>Raksha Bandhan 2027 is on Tuesday, 17 August 2027 (Shravan Purnima). Drik Panchang gives the time to tie rakhi as 5:51 AM to 12:58 PM in New Delhi, and Bhadra ends before sunrise, so the whole morning is fine. It is a restricted holiday on the central list; Independence Day (Sun 15 Aug) and Janmashtami (Wed 25 Aug) are gazetted.</strong></p>

<p style="font-size:14px;color:#555">Last checked: 24 Dec 2026 · Date and muhurat: <a href="{DR}" target="_blank" rel="noopener">Drik Panchang Raksha Bandhan 2027</a>, <a href="{DJ}" target="_blank" rel="noopener">Janmashtami &amp; Dahi Handi 2027</a> · Holidays: <a href="{DOPT}" target="_blank" rel="noopener">DoPT holiday list 2027 (PDF)</a></p>

<div style="padding:18px 20px;border:1px solid #d9e6df;border-radius:12px;background:#f6fbf8;margin:18px 0">
<h2 style="margin-top:0">Quick answer</h2>
<ul>
<li><strong>Raksha Bandhan 2027:</strong> Tuesday, 17 August 2027.</li>
<li><strong>Rakhi time (New Delhi):</strong> 5:51 AM – 12:58 PM (about 7 hours).</li>
<li><strong>Bhadra:</strong> over before sunrise — no Bhadra in the rakhi window.</li>
<li><strong>Purnima tithi:</strong> 10:28 AM, 16 Aug → 12:58 PM, 17 Aug.</li>
<li><strong>Holiday:</strong> restricted holiday (DoPT); state lists may differ.</li>
<li><strong>Long weekend:</strong> take Mon 16 Aug off → Sat 14 to Tue 17 August.</li>
<li><strong>Next:</strong> Janmashtami Wed 25 Aug, Dahi Handi Thu 26 Aug, Ganesh Chaturthi Sat 4 Sep.</li>
</ul>
</div>

{lead(True)}

<h2>Raksha Bandhan 2027 date and rakhi muhurat</h2>
<table>
<thead><tr><th>Item</th><th>2027 (New Delhi)</th></tr></thead>
<tbody>
<tr><td>Raksha Bandhan</td><td><strong>Tuesday, 17 August 2027</strong></td></tr>
<tr><td>Thread ceremony (rakhi) time</td><td>05:51 AM – 12:58 PM (7 h 06 min)</td></tr>
<tr><td>Bhadra</td><td>Ends before sunrise on 17 August</td></tr>
<tr><td>Purnima tithi begins</td><td>10:28 AM, Monday 16 August 2027</td></tr>
<tr><td>Purnima tithi ends</td><td>12:58 PM, Tuesday 17 August 2027</td></tr>
<tr><td>Central govt status</td><td>Restricted holiday (DoPT list, Annexure II)</td></tr>
</tbody>
</table>
<p>Source: <a href="{DR}" target="_blank" rel="noopener">Drik Panchang, Raksha Bandhan 2027</a> (New Delhi), checked 24 Dec 2026; holiday status from the <a href="{DOPT}" target="_blank" rel="noopener">DoPT 2027 holiday OM</a>. Traditional texts prefer the afternoon (Aparahna) for rakhi, but in 2027 Purnima ends at 12:58 PM, so the window sits in the morning. Times move a few minutes by city — Mumbai and Kolkata families should check their own city or ask the family priest.</p>

<h2>Best time within the day</h2>
<p>Tie the rakhi in the morning of 17 August — the earlier, the calmer. In Delhi the window opens at sunrise (5:51 AM) and closes at 12:58 PM, when Purnima ends. If a brother or sister is travelling that day, tie it before leaving; a lot of families do it straight after the morning bath and puja, then sit down to a festive lunch. If you post a rakhi to a brother in another city, send it a week or more ahead: August is monsoon season and deliveries slow down.</p>

<h2>August 2027: the festival fortnight around Rakhi</h2>
<table>
<thead><tr><th>Date</th><th>Festival</th><th>Holiday status (DoPT 2027)</th></tr></thead>
<tbody>
<tr><td>Sun 15 Aug</td><td>Independence Day · Parsi New Year (Navroz)</td><td>Gazetted · restricted</td></tr>
<tr><td>Sun 15 Aug</td><td>Milad-un-Nabi (moon-dependent)</td><td>Gazetted (date may shift)</td></tr>
<tr><td><strong>Tue 17 Aug</strong></td><td><strong>Raksha Bandhan</strong></td><td>Restricted</td></tr>
<tr><td>Wed 25 Aug</td><td>Krishna Janmashtami (Ashtami 8:24 PM, 24 Aug → 7:19 PM, 25 Aug)</td><td>Gazetted (Vaishnav)</td></tr>
<tr><td>Thu 26 Aug</td><td>Dahi Handi (Mumbai, Maharashtra)</td><td>–</td></tr>
<tr><td>Sat 4 Sep</td><td><a href="https://suzutravels.com/ganesh-chaturthi-2027/">Ganesh Chaturthi 2027</a></td><td>Restricted</td></tr>
<tr><td>Sun 12 Sep</td><td>Onam (Thiru Onam)</td><td>Restricted</td></tr>
</tbody>
</table>
<p>Sources: <a href="{DOPT}" target="_blank" rel="noopener">DoPT holiday list 2027</a>; Janmashtami and Dahi Handi from <a href="{DJ}" target="_blank" rel="noopener">Drik Panchang</a>. For the whole year see our <a href="https://suzutravels.com/india-festival-calendar-2027/">India festival calendar 2027</a> and <a href="https://suzutravels.com/long-weekends-2027/">long weekends 2027</a>.</p>

<h2>How to plan a trip around Raksha Bandhan 2027</h2>
<p><strong>The long weekend.</strong> Independence Day falls on a Sunday in 2027, which costs office-goers a holiday, but Rakhi on Tuesday saves it: one day of leave on Monday 16 August gives four days (Sat 14 – Tue 17 Aug). Expect full trains and higher flight fares on the Friday evening and on Tuesday night, when everyone heads back.</p>
<p><strong>Book early.</strong> Indian Railways opens reservations about 60 days before the journey, so seats for 14 August open around mid-June 2027 and for 17 August around 18 June. Sisters travelling to a brother's home (or the other way) should book the day bookings open — Rakhi trains on busy routes such as Delhi–Lucknow, Delhi–Jaipur and Mumbai–Pune go waitlisted fast. Our <a href="https://suzutravels.com/delhi-to-agra-train/">Delhi to Agra train</a> guide lists the fastest daytime options for a short family hop.</p>
<p><strong>Monsoon reality.</strong> Mid-August is the wettest part of the year across most of north and central India. Himachal and Uttarakhand hill roads see landslides in heavy spells; plan buffer days and check road status the morning you drive. Read <a href="https://suzutravels.com/india-in-august/">India in August</a> for the dry-side options.</p>

<h3>Where to go for the Rakhi long weekend</h3>
<ul>
<li><strong>Ladakh and Spiti (rain shadow):</strong> the high, dry side of the Himalaya stays mostly clear while the plains get rain. Ladakh needs a few days to acclimatise and a permit for Nubra and Pangong — see <a href="https://suzutravels.com/ladakh-permit/">Ladakh permit</a> and <a href="https://suzutravels.com/khardung-la/">Khardung La</a>. Four days is tight; add Janmashtami week if you can.</li>
<li><strong>Amarnath Yatra finale:</strong> the yatra traditionally ends on Shravan Purnima, the Raksha Bandhan day, with the Chhari Mubarak reaching the cave. 2027 yatra dates were not announced when we checked (Dec 2026) — follow our <a href="https://suzutravels.com/pilgrimage-tours/amarnath-yatra/">Amarnath Yatra 2027</a> page.</li>
<li><strong>Mathura and Vrindavan for Janmashtami:</strong> stay on after Rakhi or come back on 24–25 August. The midnight celebration at Banke Bihari and the Krishna Janmabhoomi draws huge crowds — see <a href="https://suzutravels.com/pilgrimage-tours/banke-bihari/">Banke Bihari timings</a>.</li>
<li><strong>Mumbai for Dahi Handi (26 Aug):</strong> human pyramids in Dadar, Thane and Girgaon the day after Janmashtami; Ganesh Chaturthi follows nine days later.</li>
<li><strong>A short family break near home:</strong> hill stations within 6–8 hours of your city, with a cab instead of driving yourself on wet ghat roads.</li>
</ul>

<h2>How to reach home (or your holiday) for Rakhi</h2>
<p>Trains are the cheapest way to reach family for Rakhi, but monsoon delays are common in August — pick a train that reaches by the evening of 16 August so the morning muhurat on the 17th is safe. Flights on 16 August evening book out on metro routes; if you fly, keep a few hours' margin, as weather diversions happen. For hill-station trips, start from the nearest railhead (Kalka, Pathankot, Dehradun, Kathgodam or Jammu) and take a cab with a driver used to monsoon roads.</p>

<h2>Raksha Bandhan 2027: what to know</h2>
<ul>
<li>Shravan Purnima is also celebrated as Narali Purnima on the Konkan coast and Avani Avittam in Tamil Nadu and Kerala (sacred-thread day), and the date shifts by region and calendar.</li>
<li>Your local panchang may show a slightly different muhurat; for rituals, follow it.</li>
<li>Banks and central offices stay open on 17 August unless your state declares a holiday.</li>
</ul>

<h2>Frequently asked questions</h2>
{faqhtml}

{lead(False)}

<p style="font-size:14px;color:#555">Suzu Travels is an HP Tourism registered travel agent (Reg. No. DTO-MND-11-243/2022, <a href="https://suzutravels.com/certificates/">certificates</a>), based in Ghumarwin, Bilaspur, Himachal Pradesh. Dates are from Drik Panchang (New Delhi) and the DoPT 2027 holiday list as checked on 24 Dec 2026. Photo: Pexels.</p>

<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>'''
open("raksha-bandhan-2027.html","w").write(html)
import re
print(len(re.sub(r'<[^>]+>',' ',html).split()), "words")
