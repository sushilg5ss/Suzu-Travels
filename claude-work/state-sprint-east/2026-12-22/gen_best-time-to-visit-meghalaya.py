import json
TD='style="border:1px solid #ccc;padding:9px;"'
TH='style="border:1px solid #ccc;padding:9px;text-align:left;background:#EDF5EE;"'
def table(head,rows):
    h=''.join(f'<th {TH}>{c}</th>' for c in head)
    b=''.join('<tr>'+''.join(f'<td {TD}>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;margin:20px 0;"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
WA="https://wa.me/917087488961?text=Hi%20Suzu%20Travels%2C%20I%20read%20your%20guide%20on%20the%20best%20time%20to%20visit%20Meghalaya.%20Please%20plan%20my%20trip%20for%20%3Cdates%3E"
Q="https://suzutravels.com/himachal-tour-packages-quote/?dest=Meghalaya"
def lead(txt):
    return f'''<div style="border:2px solid #D4AF37;background:#FFFBEF;padding:18px 20px;margin:24px 0;border-radius:10px;">
<p style="margin:0 0 10px;">{txt}</p>
<p style="margin:0;"><a href="{WA}"><strong>WhatsApp your dates</strong></a> &nbsp;|&nbsp; <a href="{Q}"><strong>Get a costed quote</strong></a> &nbsp;|&nbsp; <a href="tel:+917087488961"><strong>Call +91 70874 88961</strong></a></p>
</div>'''
months=[("January","15.2 / 5.7","12.6","1.6","17.2 / 6.6","15.5","Cold, dry, sunny. Treks, caves, Dawki.","Best"),
("February","17.5 / 7.5","15.4","1.9","18.8 / 8.7","53.7","Dry and mild. Quiet weekdays.","Best"),
("March","21.4 / 11.2","42.7","4.0","21.4 / 12.1","364.1","Spring, warm, first showers in Sohra.","Good"),
("April","23.4 / 14.1","131.4","9.9","22.7 / 14.4","792.4","Pre-monsoon storms begin.","Fair"),
("May","23.7 / 15.6","244.5","16.1","23.1 / 16.1","1,297.1","Monsoon arrives; falls fill up.","Monsoon"),
("June","24.2 / 17.4","423.7","18.0","23.1 / 17.7","2,608.1","Very wet; landslide risk.","Monsoon"),
("July","24.2 / 17.9","402.0","17.3","22.9 / 18.1","2,665.4","Wettest in Sohra; falls at peak.","Monsoon"),
("August","24.4 / 17.7","328.4","17.3","23.6 / 18.2","1,768.7","Wet, green, misty.","Monsoon"),
("September","23.7 / 16.8","270.1","14.5","23.9 / 17.6","1,089.7","Rain easing; falls still strong.","Fair"),
("October","21.9 / 14.2","197.2","8.4","24.0 / 15.3","461.4","Post-monsoon: falls + clearer skies.","Very good"),
("November","19.3 / 10.4","24.7","1.5","21.8 / 11.4","49.3","Dry, clear, harvest festivals.","Best"),
("December","16.4 / 7.2","7.2","0.7","18.8 / 8.2","10.2","Driest month; Christmas in Shillong.","Best")]
mt=table(["Month","Shillong high / low (°C)","Shillong rain (mm)","Shillong rainy days","Sohra high / low (°C)","Sohra rain (mm)","What it is like","Our rating"],[list(m) for m in months])
faq=[
("Which is the best month to visit Meghalaya?","November to February is the best stretch for most travellers. December is the driest month in Shillong (about 7 mm of rain and less than one rainy day on average), so treks, caves, viewpoints and the Dawki river are at their easiest. Choose October if you also want strong waterfalls."),
("When is the best time to see the waterfalls in Meghalaya?","The falls are fullest from June to September, but rain, cloud and slippery roads often hide them. October is the best balance: the monsoon has ended, Meghalaya Tourism says the waterfalls and rivers are still flowing well, and the skies start to clear. By January most falls, including Nohkalikai, are thin."),
("Is it safe to visit Meghalaya in the monsoon?","Yes, with care. Sohra gets about 2,600 mm of rain in each of June and July (IMD 1991–2020 normals), so expect closed viewpoints, slow roads and occasional landslides. Meghalaya Tourism says swimming and water activities are not allowed in most areas during the monsoon. Keep a spare day and travel only in daylight."),
("When is the Dawki river clearest?","Usually from November to March, with December to February the most reliable, because little rain falls and less soil washes into the Umngot. In the monsoon the water turns brown and boating can stop. In late 2025 road-work soil also clouded the river, so ask for a same-day photo before you drive there."),
("Does it snow in Meghalaya?","No, not normally. Shillong's coldest month, January, averages 15.2°C by day and 5.7°C at night (IMD 1991–2020). You may see frost on clear mornings around Upper Shillong, Laitlum and Shillong Peak. For snow in the North-East, look at North Sikkim or Tawang instead."),
("How many days are enough for Meghalaya?","Five days from Guwahati covers Shillong, Sohra (Cherrapunji), Dawki and Mawlynnong at a comfortable pace, plus the Nongriat root-bridge trek if you are fit. Add two days for Kaziranga in Assam, whose safari season usually runs November to April."),
("What is the cheapest time to visit Meghalaya?","Demand, and usually hotel rates, are lowest in the monsoon (June to September) and on weekdays in February and March, and highest around Christmas and New Year in Shillong. Suzu has no fixed Meghalaya package price on its site yet, so we send a costed quote for your dates within 24 hours."),
]
faqhtml=''.join(f'<h3>{q}</h3>\n<p>{a}</p>\n' for q,a in faq)
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
L=lambda u,t: f'<a href="https://suzutravels.com/{u}/">{t}</a>'
html=f'''<p><strong>The best time to visit Meghalaya is November to February, when Shillong and Sohra (Cherrapunji) are dry, sunny and cool, and treks, caves and the clear Dawki river are at their best. Choose October if you want full waterfalls without monsoon rain. June to September is very wet, green and dramatic, but slow and often cloudy.</strong></p>

<div style="background:#EDF5EE;border-left:4px solid #1B5E20;padding:16px 20px;margin:24px 0;border-radius:8px;">
<p style="margin:0 0 8px;"><strong>Quick answer (checked December 2026)</strong></p>
<ul style="margin:0;padding-left:20px;">
<li><strong>Best overall:</strong> November to February. December is the driest month (Shillong about 7 mm of rain, under 1 rainy day).</li>
<li><strong>Best for waterfalls:</strong> October (falls still strong, skies clearing). Peak flow is June to September.</li>
<li><strong>Best for treks and caves:</strong> November to February (Meghalaya Tourism: winter is the driest, sunniest season).</li>
<li><strong>Best for the Dawki river:</strong> December to February, usually clearest.</li>
<li><strong>Avoid if you want views:</strong> mid-May to September. Sohra gets about 2,600 mm in each of June and July.</li>
<li><strong>Snow:</strong> no. January nights in Shillong average 5.7°C.</li>
<li><strong>Days needed:</strong> 5 from Guwahati, 7 with Kaziranga.</li>
</ul>
</div>

{lead("<strong>Planning Meghalaya?</strong> Tell us your dates and starting city. We send a day-wise plan and a costed quote with hotels and car in 24 hours.")}

<h2>Meghalaya weather month by month</h2>
<p>The table uses India Meteorological Department (IMD) 1991–2020 normals for Shillong (about 1,500 m) and Sohra, better known as Cherrapunji. Rainy days are days with 2.5 mm of rain or more. Sohra is one of the wettest places on Earth (about 11,176 mm a year), yet it is almost dry from November to February.</p>
{mt}
<p><em>Source: IMD climate normals 1991–2020 for Shillong (C.S.O.) and Cherrapunji, checked December 2026. Ratings are Suzu's view for a sightseeing trip. Averages hide cold snaps and freak storms, so check the IMD forecast two days before you travel.</em></p>

<h2>Season by season: which one fits your trip?</h2>
<p>Meghalaya Tourism divides the year into four seasons. Here is what each one means on the ground.</p>

<h3>Winter, November to February: the best time for most trips</h3>
<p>Meghalaya Tourism calls winter "the driest season of the year" and the sunniest, when hikers and campers can reach "the remotest corners". It is also the best time for caves such as Mawsmai and Arwah. Days are 15–19°C in Shillong and nights drop to 6–10°C, so carry a warm jacket. The Umngot river at Dawki is normally clearest now. The trade-off: waterfalls shrink, and Shillong is busy and pricier from about 20 December to 2 January. Read our {L("meghalaya-in-december","Meghalaya in December")} and {L("meghalaya-in-january","Meghalaya in January")} guides for day plans.</p>

<h3>Spring, March and April: warm, green and quieter</h3>
<p>Meghalaya Tourism describes March and April as spring with "a lot of sunny days". March is a good, quieter alternative to winter, with Shillong highs around 21°C. By April storms build in the afternoons, and Sohra already gets about 790 mm of rain in the month. Start sightseeing early and keep afternoons flexible.</p>

<h3>Monsoon, May to September: waterfalls at full power</h3>
<p>This is when Meghalaya earns its name, "abode of clouds". Nohkalikai, Seven Sisters and Elephant Falls are at their fullest and the hills are deep green. But roads slow down, viewpoints vanish in cloud, and landslides can close routes for hours. Meghalaya Tourism notes that swimming and water activities are not permitted in most areas during these months, and Dawki boating is not the glass-clear experience you see in photos. Go only if you enjoy rain and can keep a spare day.</p>

<h3>Post-monsoon, October and November: the sweet spot</h3>
<p>In Meghalaya Tourism's words, it is "a good time to still catch the resplendent waterfalls and rivers" while "the clouds clear". It is also harvest season, when many traditional festivals take place. October still has 8 rainy days in Shillong, so carry a light rain jacket; November is almost dry.</p>

<h2>Best time for specific things in Meghalaya</h2>
{table(["What you want","Best months","Why"],[
["Waterfalls (Nohkalikai, Seven Sisters, Krang Suri)","October; June–September for peak flow","Full flow; October adds clearer views"],
["Nongriat double-decker root-bridge trek","November to February","Dry steps; about 3,000–3,500 steps each way"],
["Dawki / Umngot river boating",f"December to February ({L('dawki-river','Dawki guide')})","Least rain, clearest water"],
["Caves (Mawsmai, Arwah, Krem Mawmluh)","November to February","Dry, safest season for caves"],
["Laitlum, Shillong Peak, sunrise views","November to January","Driest, sharpest air"],
["Mawlynnong village",f"October to April ({L('mawlynnong-village','Mawlynnong guide')})","Closed to day visitors on Sundays"],
["Kaziranga add-on (Assam)",f"November to April ({L('india-tours/kaziranga-national-park','Kaziranga guide')})","Safari season; park shuts in the monsoon"],
["Fewer crowds","June to September; weekdays in Feb–Mar","Lowest demand"],
])}

<h2>Festivals and busy periods to plan around</h2>
<ul>
<li><strong>Christmas and New Year (about 20 Dec–2 Jan):</strong> Shillong's busiest week. Book hotels and cars early.</li>
<li><strong>Post-monsoon harvest festivals (Oct–Nov):</strong> Meghalaya Tourism says many traditional festivals happen across the state in this season.</li>
<li><strong>Wangala, the "Hundred Drums" festival of the Garo people:</strong> held between September and December, with each village setting its own date. Confirm the year's date locally before you travel to the Garo Hills.</li>
<li><strong>Behdienkhlam (Jowai, Jaintia Hills):</strong> a July festival held just after sowing (8 July in 2024). It falls in the monsoon, so plan extra time for roads.</li>
<li><strong>Long weekends and Puja holidays:</strong> Shillong and Sohra get crowded. Go on weekdays if you can.</li>
</ul>

<h2>How many days do you need?</h2>
<p>Five days from Guwahati is the right length for a first trip: Shillong (1 day), Sohra and its waterfalls and caves (1–2 days, add the root-bridge trek if fit), and a long day for Dawki and Mawlynnong. Add two days to see Kaziranga. Our {L("places-to-visit-in-meghalaya","places to visit in Meghalaya")} guide has a full 5-day plan and 16 sights; for the capital itself see {L("places-to-visit-in-shillong","places to visit in Shillong")}.</p>

<h2>How to reach Meghalaya</h2>
{table(["Route","Distance","Notes"],[
["Guwahati railway station → Shillong","104 km","East Khasi Hills district website; about 3 hours by road"],
["Guwahati airport → Shillong","about 128 km","Most travellers fly into Guwahati"],
["Shillong → Sohra (Cherrapunji)","55 km","Meghalaya Tourism"],
["Shillong → Mawlynnong","72–76 km","Meghalaya Tourism"],
["Shillong → Dawki","80–85 km","Via NH 206, about 3 hours"],
])}
<p>There is no train to Shillong; travel is by taxi or shared Sumo from Guwahati. In the monsoon add one to two hours to every road time.</p>

<h2>Honest notes before you book</h2>
<ul>
<li>Weather changes fast in the Khasi Hills. Meghalaya Tourism itself says you can experience "all seasons in a single day".</li>
<li>Do not plan Dawki as the only reason for your trip. Even in winter, the water can be cloudy after road work or rare rain.</li>
<li>Winter days are short (sunset around 4:45–5:05 pm in December and January). Start by 7 am on Sohra and Dawki days.</li>
<li>Suzu does not yet publish a fixed price for Meghalaya. We cost each trip for your dates, hotel level and starting city.</li>
<li>Suzu Travels is an HP Tourism registered travel agent ({L("certificates","Reg. No. DTO-MND-11-243/2022")}), based in Himachal Pradesh. We plan North-East trips on request.</li>
</ul>

{lead("<strong>Want Meghalaya at its best?</strong> Send your travel month and how many days you have. We will suggest the right season, route and hotels and send a costed quote within 24 hours.")}

<h2>Frequently asked questions</h2>
{faqhtml}
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
'''
open('m6.html','w').write(html)
import re
txt=re.sub(r'<script.*?</script>','',html,flags=re.S); txt=re.sub(r'<[^>]+>',' ',txt)
print(len(txt.split()),'words', len(html),'bytes')
for b in ['24/7','24x7','guaranteed','most trusted','No.1','verified','vetted']:
    if b.lower() in html.lower(): print('BANNED',b)
