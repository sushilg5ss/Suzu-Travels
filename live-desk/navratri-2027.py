import json, urllib.parse, hashlib
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Navratri and Dussehra 2027. Please plan my trip for <dates>")
drik_nav = "https://www.drikpanchang.com/navratri/ashwin-shardiya-navratri-dates.html?year=2027"
drik_ghat = "https://www.drikpanchang.com/navratri/shardiya-navratri-ghatasthapana.html?year=2027"
drik_vd = "https://www.drikpanchang.com/festivals/vijayadashami/vijayadashami-date-time.html?year=2027"
drik_mys = "https://www.drikpanchang.com/dasara/mysore/mysore-dasara-date-time.html?year=2027"
dopt = "https://www.gconnect.in/gc22/wp-content/uploads/2026/07/Holiday-list-2027.pdf"
def a(u,t,ext=True):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' if ext else f'<a href="{u}">{t}</a>'
lead = lambda first: f'''<div style="padding:18px 20px;border:1px solid #e8d9a8;border-radius:12px;background:#fffaf0;margin:18px 0">
<p style="margin-top:0"><strong>{first}</strong> Garba nights in Gujarat, Durga Puja in Kolkata, Dasara in Mysuru or Kullu Dussehra in the hills — tell us your dates, group size and starting city.</p>
<p style="margin-bottom:0"><a href="{wa}" target="_blank" rel="noopener">WhatsApp us</a> &nbsp; <a href="https://suzutravels.com/himachal-tour-packages-quote/?dest=Navratri%202027">Get a costed quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a>{' &nbsp; <a href="mailto:info@suzutravels.com">info@suzutravels.com</a>' if 'trip' in first.lower() and 'Ready' in first else ''}</p>
</div>'''
faq = [
("When is Navratri in 2027?", "Sharad Navratri 2027 begins with Ghatasthapana on Thursday, 30 September 2027 and ends with Maha Navami on Friday, 8 October. Dussehra (Vijayadashami) follows on Saturday, 9 October 2027. Drik Panchang lists these dates for New Delhi, and the central government holiday list 2027 also gives Dussehra on 9 October."),
("What is the Ghatasthapana muhurat for Navratri 2027?", "Drik Panchang gives the Ghatasthapana muhurat as 8:05 AM to 10:12 AM on Thursday, 30 September 2027 in New Delhi, with Abhijit muhurat from 11:47 AM to 12:35 PM as a second option. Pratipada tithi begins at 8:05 AM on 30 September. Times change slightly by city, so check your own city or ask your family priest."),
("When is Dussehra 2027?", "Dussehra, also called Vijayadashami, is on Saturday, 9 October 2027. Drik Panchang gives the Vijay muhurat as 2:05 PM to 2:52 PM in New Delhi. Ravan Dahan at Ramlila grounds is held in the evening. In Bengal, Vijaya Dashami and idol immersion fall on Sunday, 10 October, and the Mysuru Dasara procession is also on 10 October."),
("When is Durga Ashtami and Maha Navami 2027?", "Durga Ashtami (Maha Ashtami) is on Thursday, 7 October 2027 and Maha Navami on Friday, 8 October, when Sandhi Puja falls early in the morning (6:03 AM to 6:51 AM in New Delhi per Drik Panchang). Kanya pujan is done on either day according to family custom. Saptami is on Wednesday, 6 October."),
("Navratri 2027 kab hai?", "Sharad Navratri 2027 guruvar, 30 September se shuru hogi. Ghatasthapana ka muhurat Delhi mein subah 8:05 se 10:12 baje tak hai. Durga Ashtami 7 October (guruvar) aur Maha Navami 8 October (shukravar) ko hai. Dussehra yani Vijayadashami shanivar, 9 October 2027 ko manaya jayega."),
("Is Dussehra 2027 a holiday?", "Yes. Dussehra (Vijaya Dashmi) on Saturday, 9 October 2027 is a gazetted holiday for central government offices in the DoPT list. Saptami (6 Oct), Mahashtami (7 Oct) and Mahanavmi (8 Oct) are restricted holidays, and state coordination committees can add one extra Dussehra day. States such as West Bengal publish their own lists, so check your state order."),
("Where is the best place to celebrate Navratri and Dussehra in India?", "For garba, go to Vadodara or Ahmedabad in Gujarat. For Durga Puja pandals, go to Kolkata from Saptami to Dashami (6–10 October 2027). For a royal procession, Mysuru Dasara ends with the Jumbo Savari on 10 October. For a mountain fair, Kullu Dussehra starts on Vijayadashami and runs for a week."),
]
faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{t}</p>" for q,t in faq)
ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faq]}, ensure_ascii=False)

html = f'''<p><strong>Navratri 2027 (Sharad Navratri) begins on Thursday, 30 September 2027 with Ghatasthapana (8:05 AM–10:12 AM in New Delhi) and ends with Maha Navami on Friday, 8 October. Durga Ashtami is on Thursday, 7 October. Dussehra (Vijayadashami) is on Saturday, 9 October 2027; Bengal's Vijaya Dashami and Mysuru's Dasara procession fall on Sunday, 10 October.</strong></p>

<p style="font-size:14px;color:#555">Last checked: 22 Dec 2026 · Dates and muhurat: {a(drik_nav,"Drik Panchang Navratri calendar")}, {a(drik_ghat,"Ghatasthapana")}, {a(drik_vd,"Vijayadashami")} · Holidays: {a(dopt,"DoPT holiday list 2027 (PDF)")}</p>

<div style="padding:18px 20px;border:1px solid #d9e6df;border-radius:12px;background:#f6fbf8;margin:18px 0">
<h2 style="margin-top:0">Quick answer</h2>
<ul>
<li><strong>Navratri starts:</strong> Thu 30 September 2027 (Ghatasthapana 8:05–10:12 AM, Delhi).</li>
<li><strong>Durga Ashtami:</strong> Thu 7 October · <strong>Maha Navami:</strong> Fri 8 October.</li>
<li><strong>Dussehra / Vijayadashami:</strong> Sat 9 October 2027 (Vijay muhurat 2:05–2:52 PM, Delhi).</li>
<li><strong>Bengal Vijaya Dashami &amp; Mysuru Jumbo Savari:</strong> Sun 10 October.</li>
<li><strong>Long weekend:</strong> Dussehra is a Saturday — take Thu 7 and Fri 8 October off for a 4-day break.</li>
<li><strong>Diwali follows</strong> 20 days later, on Fri 29 October 2027.</li>
</ul>
</div>

{lead("Plan a Navratri or Dussehra 2027 trip with Suzu — hotel + cab + guide, costed quote in 24 hours.")}

<h2>Navratri 2027 calendar: day, date, goddess and colour</h2>
<table>
<thead><tr><th>Day</th><th>Date</th><th>Puja</th><th>Colour of the day</th></tr></thead>
<tbody>
<tr><td>Day 1</td><td>Thu 30 Sep</td><td>Ghatasthapana, Shailputri Puja</td><td>Yellow</td></tr>
<tr><td>Day 2</td><td>Fri 1 Oct</td><td>Brahmacharini Puja, Chandra Darshan</td><td>Green</td></tr>
<tr><td>Day 3</td><td>Sat 2 Oct</td><td>Chandraghanta Puja, Sindoor Tritiya</td><td>Grey</td></tr>
<tr><td>Day 4</td><td>Sun 3 Oct</td><td>Kushmanda Puja</td><td>Orange</td></tr>
<tr><td>Day 5</td><td>Mon 4 Oct</td><td>Skandamata Puja, Upang Lalita Vrat</td><td>White</td></tr>
<tr><td>Day 6</td><td>Tue 5 Oct</td><td>Katyayani Puja</td><td>Red</td></tr>
<tr><td>Day 7</td><td>Wed 6 Oct</td><td>Kalaratri Puja, Saraswati Avahan (Saptami)</td><td>Royal blue</td></tr>
<tr><td>Day 8</td><td>Thu 7 Oct</td><td><strong>Durga Ashtami</strong>, Mahagauri Puja, Saraswati Puja</td><td>Pink</td></tr>
<tr><td>Day 9</td><td>Fri 8 Oct</td><td><strong>Maha Navami</strong>, Sandhi Puja 6:03–6:51 AM</td><td>Purple</td></tr>
<tr><td>Day 10</td><td>Sat 9 Oct</td><td><strong>Vijayadashami (Dussehra)</strong>, Ayudha Puja, Navratri Parana</td><td>–</td></tr>
</tbody>
</table>
<p>Source: {a(drik_nav,"Drik Panchang Shardiya Navratri 2027 calendar")} (New Delhi), checked 22 Dec 2026. In 2027 the Pratipada tithi begins at 8:05 AM on 30 September and ends before sunrise next day, so Ghatasthapana is done on the 30th. That is why the calendar runs to a tenth day. Your family panchang may differ by a day for Ashtami or Navami — follow it for rituals.</p>

<h2>Ghatasthapana and Dussehra muhurat 2027</h2>
<table>
<thead><tr><th>Ritual</th><th>Date</th><th>Time (New Delhi)</th></tr></thead>
<tbody>
<tr><td>Ghatasthapana muhurat</td><td>Thu 30 Sep</td><td>8:05 AM – 10:12 AM</td></tr>
<tr><td>Ghatasthapana Abhijit muhurat</td><td>Thu 30 Sep</td><td>11:47 AM – 12:35 PM</td></tr>
<tr><td>Sandhi Puja</td><td>Fri 8 Oct</td><td>6:03 AM – 6:51 AM</td></tr>
<tr><td>Dashami tithi</td><td>9–10 Oct</td><td>9:01 AM on 9 Oct to 11:40 AM on 10 Oct</td></tr>
<tr><td>Vijay muhurat (Dussehra)</td><td>Sat 9 Oct</td><td>2:05 PM – 2:52 PM</td></tr>
<tr><td>Bengal Vijayadashami (Aparahna)</td><td>Sun 10 Oct</td><td>1:18 PM – 3:38 PM</td></tr>
</tbody>
</table>
<p>Sources: {a(drik_ghat,"Drik Panchang Ghatasthapana 2027")} and {a(drik_vd,"Vijayadashami 2027")}, checked 22 Dec 2026. For Mysuru, Drik Panchang gives Dasara on Sunday, 10 October with Vijaya muhurat 2:10–2:57 PM ({a(drik_mys,"Mysore Dasara 2027")}).</p>

<img src="https://suzutravels.com/wp-content/uploads/2026/12/navratri-dussehra-2027-kullu-lanterns.webp" alt="Rows of multicoloured paper lanterns hung above a festival pavilion at Kullu Dussehra, Himachal Pradesh" width="1600" height="898" loading="lazy" style="width:100%;height:auto;border-radius:10px" />
<p style="font-size:13px;color:#666">Paper lanterns over the fair ground at Kullu Dussehra. Photo: Gannu03, {a("https://commons.wikimedia.org/wiki/File:Decorative_paper_lanterns_at_Kullu_Dussehra_festival.jpg","CC BY-SA 4.0, via Wikimedia Commons")}.</p>

<h2>Navratri and Dussehra 2027 holidays</h2>
<table>
<thead><tr><th>Date</th><th>Occasion</th><th>Central government list (DoPT)</th></tr></thead>
<tbody>
<tr><td>Wed 6 Oct</td><td>Dussehra (Saptami)</td><td>Restricted holiday</td></tr>
<tr><td>Thu 7 Oct</td><td>Dussehra (Mahashtami)</td><td>Restricted holiday</td></tr>
<tr><td>Fri 8 Oct</td><td>Dussehra (Mahanavmi)</td><td>Restricted holiday</td></tr>
<tr><td>Sat 9 Oct</td><td>Dussehra (Vijaya Dashmi)</td><td><strong>Gazetted holiday</strong></td></tr>
</tbody>
</table>
<p>Source: {a(dopt,"DoPT holiday list 2027")}, checked 22 Dec 2026. State coordination committees may also choose "an additional day for Dussehra". West Bengal, Odisha, Tripura, Karnataka and other states announce their own Puja holidays — check your state order before booking. The <a href="https://suzutravels.com/india-festival-calendar-2027/">India festival calendar 2027</a> lists every other festival date.</p>

<h2>Where to go for Navratri and Dussehra 2027</h2>
<table>
<thead><tr><th>Place</th><th>What happens</th><th>Key 2027 days</th></tr></thead>
<tbody>
<tr><td>Vadodara &amp; Ahmedabad, Gujarat</td><td>Garba and dandiya every night of Navratri in big open grounds and society courtyards; Ambaji temple holds garba in Chachar Chowk</td><td>30 Sep – 8 Oct (nights)</td></tr>
<tr><td>Kolkata, West Bengal</td><td>Durga Puja pandal hopping, dhunuchi dance, sindoor khela, immersion</td><td>Saptami 6 Oct – Bengal Dashami 10 Oct</td></tr>
<tr><td>Mysuru, Karnataka</td><td>Palace illumination, Ayudha Puja and the Jumbo Savari elephant procession from Mysore Palace to Bannimantapa</td><td>Procession Sun 10 Oct</td></tr>
<tr><td>Kullu, Himachal</td><td>Lord Raghunath's rath yatra and hundreds of valley deities gathered at Dhalpur for a week-long fair</td><td>Starts on Vijayadashami — expected from 9 Oct for 7 days (confirm when the district announces)</td></tr>
<tr><td>Delhi &amp; Varanasi</td><td>Ramlila stages every evening; Ravan Dahan on Dussehra. Ramnagar (Varanasi) runs a month-long traditional Ramlila</td><td>Ravan Dahan Sat 9 Oct evening</td></tr>
<tr><td>Jagdalpur (Bastar), Chhattisgarh</td><td>Bastar Dussehra, a tribal festival of about 75 days centred on Goddess Danteshwari, with a wooden chariot pulled through town</td><td>Main rath days around Navratri–Dashami</td></tr>
<tr><td>Devi temples (Vaishno Devi, Naina Devi, Chintpurni, Jwala Ji, Kamakhya)</td><td>Navratri melas — biggest crowds of the year</td><td>30 Sep – 8 Oct</td></tr>
</tbody>
</table>
<p>See also: <a href="https://suzutravels.com/best-durga-puja-trip-in-india/">best Durga Puja trip in India</a>, our <a href="https://suzutravels.com/mysore-dasara-2026-dates-tickets-and-schedule/">Mysore Dasara guide</a>, <a href="https://suzutravels.com/places-to-visit-in-ahmedabad/">places to visit in Ahmedabad</a> and the <a href="https://suzutravels.com/pilgrimage-tours/51-shakti-peeth/">51 Shakti Peeth list</a> for Navratri darshan.</p>

<h2>How to plan a trip around Navratri and Dussehra 2027</h2>
<ul>
<li><strong>Book trains 60 days ahead.</strong> Indian Railways opens reservations 60 days before travel, so tickets for 30 September open around 1 August 2027 and for the Dussehra weekend around 10 August. Puja trains to Kolkata and Gujarat fill on day one.</li>
<li><strong>Use the 4-day break.</strong> Dussehra is a Saturday. Taking leave on Thu 7 and Fri 8 October (both restricted holidays) gives Thursday to Sunday — enough for Kolkata's last four Puja days or Mysuru's Navami-to-procession run.</li>
<li><strong>Garba nights start late.</strong> Big Gujarat grounds usually get going after 9 PM and many need passes or a dress code. Stay close to the venue and plan to sleep late.</li>
<li><strong>Weather:</strong> early October is post-monsoon — warm and humid in Kolkata and Gujarat, pleasant in Mysuru, cool evenings in Kullu. Carry a light jacket for the hills.</li>
<li><strong>Temple crowds:</strong> at Shakti Peeths, go early on weekdays (Mon 4 or Tue 5 October) and avoid Ashtami and Navami if you have elders or children with you.</li>
<li><strong>Combine with Diwali:</strong> Diwali is on 29 October 2027, so a long autumn holiday can take in both. Our <a href="https://suzutravels.com/diwali-2027/">Diwali 2027 guide</a> has the dates.</li>
<li><strong>Spring Navratri:</strong> if you were looking for the March–April festival, see <a href="https://suzutravels.com/chaitra-navratri-2027/">Chaitra Navratri 2027</a> (starts 7 April 2027).</li>
</ul>

<h2>Best time to visit within the day</h2>
<p>For pandals in Kolkata, go late morning on Saptami and Ashtami before the evening crowds, or after midnight when queues thin. For garba, arrive around 9–10 PM. For temples, the first aarti at dawn is calmest. For Ravan Dahan and the Mysuru procession, reach the ground at least two to three hours early for a place to stand.</p>

<h2>How to reach the main Navratri and Dussehra cities</h2>
<table>
<thead><tr><th>Place</th><th>Nearest airport</th><th>Nearest railway station</th></tr></thead>
<tbody>
<tr><td>Vadodara</td><td>Vadodara Airport (BDQ)</td><td>Vadodara Junction (BRC)</td></tr>
<tr><td>Ahmedabad</td><td>Sardar Vallabhbhai Patel International (AMD)</td><td>Ahmedabad Junction (ADI); Metro serves the city</td></tr>
<tr><td>Kolkata</td><td>Netaji Subhas Chandra Bose International (CCU)</td><td>Howrah (HWH) and Sealdah (SDAH); Kolkata Metro for pandals</td></tr>
<tr><td>Mysuru</td><td>Mysuru Airport (MYQ); Bengaluru (BLR) has more flights</td><td>Mysuru Junction (MYS)</td></tr>
<tr><td>Kullu</td><td>Bhuntar / Kullu–Manali Airport (KUU)</td><td>No railhead nearby; Chandigarh is the usual rail point, then road</td></tr>
</tbody>
</table>

<h2>FAQ: Navratri and Dussehra 2027</h2>
{faq_html}

{lead("Ready for Navratri 2027? Plan the trip with Suzu — hotel + cab + guide, costed quote in 24 hours.")}

<p style="font-size:13px;color:#666">Suzu Travels is an HP Tourism registered travel agent (Reg. No. DTO-MND-11-243/2022, <a href="https://suzutravels.com/certificates/">certificates</a>), based in Ghumarwin, Bilaspur, Himachal Pradesh. Festival dates are from Drik Panchang and the DoPT list as checked on 22 Dec 2026; event schedules (garba passes, procession routes, Kullu fair dates) are announced by local organisers closer to the time.</p>

<script type="application/ld+json">
{ld}
</script>'''
open("navratri-2027.html","w").write(html)
print(len(html), hashlib.sha256(html.encode()).hexdigest())
import re; txt=re.sub(r'<script.*?</script>','',html,flags=re.S); txt=re.sub(r'<[^>]+>',' ',txt); print(len(txt.split()),'words')
for w in ["24/7","24x7","guaranteed","most trusted","No.1","best DMC","verified"]:
    if w.lower() in html.lower(): print("BANNED",w)
