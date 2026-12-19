import json,hashlib,re
S='https://suzutravels.com'
WA='https://wa.me/917087488961?text=Hi%20Suzu%20Travels%2C%20I%20read%20your%20guide%20on%20Amrit%20Udyan.%20Please%20plan%20my%20trip%20for%20%3Cdates%3E'
PR26='https://presidentofindia.nic.in/press_releases/president-india-graces-opening-amrit-udyan-0'
PR26a='https://presidentofindia.nic.in/press_releases/amrit-udyan-open-public-february-3'
SUM='https://presidentofindia.nic.in/press_releases/summer-annuals-amrit-udyan-open-public-august-16-september-15'
P25='https://presidentofindia.gov.in/press_releases/amrit-udyan-open-public-february-2-0'
P24='https://presidentofindia.nic.in/press_releases/amrit-udyan-open-public-february-2'
P24b='https://presidentofindia.gov.in/press_releases/now-visitors-can-visit-amrit-udyan-till-6-pm-instead-5-pm'
P23='https://presidentofindia.nic.in/press_releases/president-india-graces-udyan-utsav-2023-gardens-open-general-public-january-31'
V='https://visit.rashtrapatibhavan.gov.in/'
AU=V+'visit/amrit-udyan/rE'
I=V+'public/public/uploads/primary_experience/instruction/'
def x(u,t): return f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>'
def l(p,t): return f'<a href="{S}/{p}/">{t}</a>'
def tbl(h,rows): return '<table>\n<thead><tr>'+''.join(f'<th>{c}</th>' for c in h)+'</tr></thead>\n<tbody>\n'+'\n'.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'\n</tbody>\n</table>'
def lead(txt): return f'''<div style="padding:18px;border:1px solid #1f6f5c;border-radius:10px;background:#f3faf7;">
<p><strong>Plan a Delhi trip with Suzu — hotel + cab + guide, costed quote in 24 h.</strong> {txt}</p>
<p><a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a> <a href="{S}/himachal-tour-packages-quote/?dest=Delhi">Get a free quote</a> <a href="tel:+917087488961">Call +91 70874 88961</a></p>
<p style="font-size:13px;">HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022 (<a href="{S}/certificates/">certificates</a>)</p>
</div>'''
faq=[
("When will Amrit Udyan open in 2027?","The 2027 spring dates had not been announced when we checked on 19 December 2026. The garden opened to the public on 31 January in 2023, 2 February in 2024 and 2025, and 3 February in 2026, so early February is a fair planning guess, not a confirmed date. The 2026 notice came out in the third week of January on the President of India website."),
("What is the Amrit Udyan ticket price?","Entry has been free in every recent season, and so is the booking. The official booking rules for 2026 say both the slot and the entry are free of cost, with no separate foreigner rate mentioned. You still need a ticket for a date and hour, plus a photo ID. Do not pay any website or agent for an Amrit Udyan entry ticket."),
("How do I book Amrit Udyan tickets online?","Use only visit.rashtrapatibhavan.gov.in. Pick Amrit Udyan, then the date, the hourly slot and the number of visitors, and keep the digital ticket on your phone. In 2026 one ticket covered up to six people and booking closed at 10 am on the day before the visit. Weekend slots are the ones to book first."),
("Can I get an Amrit Udyan ticket at the gate?","Do not count on it. The February 2026 opening release said there would be no on-the-spot booking that year, and the August–September 2026 season was also online only. Walk-in entry was allowed in 2025, so older articles still mention counters and kiosks. Check the 2027 notice, but book online if you can."),
("Which metro station is nearest to Amrit Udyan?","Central Secretariat, on the Yellow and Violet lines, is the practical one. The official page puts it about 2 km from Gate No. 35 and lists a free shuttle from the station's Gate No. 4. In 2026 buses ran every 30 minutes from 9.30 am. Shivaji Stadium on the Airport Express line is also listed at about 2 km."),
("Is Amrit Udyan the same as the Mughal Garden in Delhi?","Yes. The gardens of Rashtrapati Bhavan, long called the Mughal Gardens, were renamed Amrit Udyan in January 2023. The place, the entry through the President's Estate and the spring season are the same. It has nothing to do with the Mughal gardens of Srinagar, such as Shalimar and Nishat, which are in Kashmir."),
("Are cameras and bags allowed inside Amrit Udyan?","Mobile phones are allowed, so phone photos are fine. The 2026 booking rules did not allow cameras, video cameras, backpacks, food, paan, gutka or cigarettes. Wallets, purses and umbrellas were allowed, and parents could carry water and milk bottles for babies. The exact list changes a little each season, so read the instructions linked on the booking page."),
]
c=f'''<p><strong>Amrit Udyan, the former Mughal Garden at Rashtrapati Bhavan in New Delhi, is closed now and normally opens in early February. The 2027 dates are not announced yet (checked 19 December 2026). In 2026 it opened from 3 February to 31 March, 10 am to 6 pm, closed on Mondays, with free entry and online booking only.</strong></p>
<p style="font-size:14px;color:#555;"><em>Last checked: 19 December 2026 · Sources: President&#8217;s Secretariat press releases 2023–2026 and the official Rashtrapati Bhavan visitor site. We update this page when the 2027 notice is out.</em></p>
<div style="padding:18px;border:1px solid #d9c27a;border-radius:10px;background:#fffaf0;">
<h2>Quick answer: Amrit Udyan 2027</h2>
<ul>
<li><strong>Status today:</strong> closed to visitors; next season expected in early February 2027 (not confirmed).</li>
<li><strong>Last spring season:</strong> 3 February – 31 March 2026.</li>
<li><strong>Timings in 2026:</strong> 10 am – 6 pm, last entry 5 pm, Tuesday to Sunday.</li>
<li><strong>Closed:</strong> every Monday, and on Holi.</li>
<li><strong>Ticket price:</strong> free, but a booked slot is needed.</li>
<li><strong>Booking:</strong> {x(AU,'visit.rashtrapatibhavan.gov.in')} only; closed at 10 am the day before in 2026.</li>
<li><strong>Entry:</strong> Gate No. 35, North Avenue. Nearest metro: Central Secretariat, with a free shuttle.</li>
</ul>
</div>
{lead("Tell us your February or March dates. We will fit the garden slot, the monuments and Agra into one plan. Price on request — costed quote in 24 hours.")}
<h2>Amrit Udyan opening date: the last four years</h2>
<p>The President&#8217;s Secretariat fixes the dates each year. The pattern is steady, which helps if you must book trains or flights before the notice comes.</p>
{tbl(['Year','Spring season for the public','Daily hours','Other closed days','Source'],[
['2027','Not announced (19 Dec 2026)','—','—','Watch the '+x(AU,'official page')],
['2026','3 February – 31 March','10 am – 6 pm','Mondays; 4 March (Holi)',x(PR26a,'Press release')],
['2025','2 February – 30 March','10 am – 6 pm','Mondays; 5, 20 and 21 February; 14 March (Holi)',x(P25,'Press release')],
['2024','2 February – 31 March','10 am – 5 pm, later extended to 6 pm','Mondays',x(P24,'Press release')+', '+x(P24b,'extension')],
['2023','31 January – 26 March','10 am – 4 pm','Mondays; 8 March (Holi)',x(P23,'Press release')],
])}
<p><strong>How to use this:</strong> if your dates are flexible, plan for the second half of February. It falls inside the season in all four years; just skip Mondays and any extra closed days in the notice. Avoid fixing a visit for 1–4 February until the notice is out.</p>
<h3>Mondays and Holi to avoid in 2027</h3>
<p>If the Monday rule stays, the closed Mondays are 1, 8, 15 and 22 February and 1, 8, 15, 22 and 29 March 2027. Holi is also on Monday 22 March 2027, so it should not cost you an extra day.</p>
<h3>Days kept for special groups</h3>
<p>Some March days are not for general visitors. In 2026 these were 3 March (defence personnel), 5 March (senior citizens), 10 March (women and tribal women&#8217;s self-help groups) and 13 March (Divyangjan). In 2025 they were 26 to 29 March. Check the 2027 list before choosing a March date.</p>
<h2>Amrit Udyan timings, ticket price and booking rules</h2>
{tbl(['Detail','2026 rule','What it means for you'],[
['Opening hours','10 am – 6 pm','Seven hourly slots in the August 2026 rules, starting 10 am to 4 pm'],
['Last entry','5 pm','The first January notice said 5.15 pm; the opening-day release and the later rules say 5 pm'],
['Weekly closed day','Monday','Maintenance day'],
['Entry fee: Indians','Free','No payment at booking or at the gate'],
['Entry fee: foreign nationals','Free','The rules make entry free and list no separate foreigner or SAARC/BIMSTEC rate'],
['Booking','Online only','No counter or kiosk booking in 2026'],
['Booking closes','10 am on the previous day','Same-day plans do not work'],
['People per ticket','Up to 6','School groups book separately'],
['ID','Photo ID with the ticket','Foreign visitors should carry the original passport'],
])}
<p style="font-size:14px;">Sources: {x(PR26,'opening release, 1 February 2026')} and {x(I+'6a71e214b3b1c_bookinginstructionsamritudyanii.pdf','official booking instructions, August 2026 (PDF)')}. The 2027 rules may differ.</p>
<h3>How to book a free slot</h3>
<ol>
<li>Open {x(V,'visit.rashtrapatibhavan.gov.in')} and choose Amrit Udyan.</li>
<li>Pick the date and hour. On 19 December 2026 no 2027 spring season had been announced to book.</li>
<li>Add the visitors. Small groups can go up to six on one ticket.</li>
<li>Save the digital ticket on your phone and carry a photo ID for every visitor.</li>
<li>Reach Gate No. 35 within your slot.</li>
</ol>
<p><strong>Good to know:</strong> many articles still say you can register at a kiosk near the gate. The January 2026 notice did mention kiosks, but the release issued on the opening day, 1 February 2026, withdrew on-the-spot booking.</p>
<h3>What you can carry</h3>
{tbl(['Allowed in 2026','Not allowed in 2026'],[
['Mobile phone, electronic keys','Camera and video camera'],
['Wallet, purse, umbrella','Backpack'],
['Water and milk bottles for babies','Food, paan, gutka, cigarettes'],
])}
<p>The spring 2026 release also allowed handbags and water bottles; the August rules were stricter. Travel light and you will be fine under either. The official page lists toilets, drinking water, first aid, wheelchairs and a cloak room.</p>
<figure><img src="{S}/wp-content/uploads/2026/12/rashtrapati-bhavan-garden-side-amrit-udyan.webp" alt="Garden side of Rashtrapati Bhavan with a long water channel and clipped trees in Amrit Udyan, New Delhi" width="1200" height="900" loading="lazy"><figcaption>The garden side of Rashtrapati Bhavan, September 2024. Photo: Tamjeed Ahmed, {x('https://commons.wikimedia.org/wiki/File:Back_side_and_gardens_of_Rashtrapati_Bhavan.jpg','CC BY-SA 4.0')}, via Wikimedia Commons.</figcaption></figure>
<h2>What you see inside</h2>
<p>The garden covers 15 acres. In spring 2026 visitors walked a fixed route: Bal Vatika, Plumeria Garden, Banyan Garden, Bonsai Garden, Babbling Brook, Central Lawn, Long Garden and Circular Garden.</p>
<ul>
<li><strong>Bal Vatika:</strong> the children&#8217;s garden, with a treehouse and a sheesham tree said to be 225 years old.</li>
<li><strong>Bonsai Garden:</strong> some trees here are more than 60 years old.</li>
<li><strong>Babbling Brook:</strong> a stream with small cascades and stepping stones, new in 2026.</li>
<li><strong>Central Lawn:</strong> the formal garden behind the main building. Nearly 5,000 dahlias line this lawn and the Long Garden.</li>
<li><strong>Circular Garden:</strong> a sunken bowl of flowers around a fountain, with more than 30 kinds of seasonal flowers, and tulips.</li>
</ul>
<p style="font-size:14px;">Source: {x(AU,'official Amrit Udyan page')}, checked 19 December 2026.</p>
<h2>Best time to visit Amrit Udyan</h2>
<h3>Best weeks</h3>
<p>Mid-February to early March is our pick. Days are mild: the IMD average high for New Delhi is 24.2°C in February and 29.9°C in March. Tulips are a short show. Visitor photos from 10 March 2024 show them still red but already dropping petals, so do not wait for late March if tulips are your reason to go. Bloom depends on each year&#8217;s weather.</p>
<h3>Best time to visit within the day</h3>
<ul>
<li><strong>10–11 am on a weekday:</strong> usually the calmest choice, with cool air and fresh flower beds.</li>
<li><strong>3–4 pm:</strong> softer light on the sandstone building. Your slot decides when you enter, so take the bus early.</li>
<li><strong>Weekends:</strong> expect more people and slots that go sooner.</li>
</ul>
<p>Allow about 1.5 to 2 hours for the walk, plus time for security and the shuttle. This is our planning estimate, not an official figure.</p>
<h2>How to reach Amrit Udyan: metro, shuttle and gate</h2>
<p>All visitors enter and leave by <strong>Gate No. 35</strong> of the President&#8217;s Estate, where North Avenue meets Rashtrapati Bhavan. Do not go to the main gates on Raisina Hill.</p>
{tbl(['From','Distance to Gate No. 35','Best way'],[
['Central Secretariat metro (Yellow and Violet lines)','2.0 km','Free shuttle from metro Gate No. 4'],
['Shivaji Stadium metro (Airport Express)','2.0 km','Auto or cab'],
['Connaught Place','2.7 km','Auto or cab'],
['New Delhi railway station','4.4 km','Yellow Line to Central Secretariat, then shuttle'],
['Hazrat Nizamuddin railway station','9.4 km','Cab'],
['Old Delhi railway station','9.5 km','Yellow Line from Chandni Chowk, then shuttle'],
['India Gate','about 4.6 km','Cab'],
['Delhi airport, Terminal 3','about 18 km','Cab, or Airport Express to Shivaji Stadium'],
])}
<p style="font-size:14px;">Station and Connaught Place distances are from the official page. India Gate and airport are road distances from OpenStreetMap routing, checked 19 December 2026.</p>
<p>In spring 2026 the shuttle ran every 30 minutes between 9.30 am and 6 pm. The last bus <em>from</em> the metro station to the garden left at 4 pm. If your slot is 4 pm, take an earlier bus or a cab.</p>
<h2>Add Rashtrapati Bhavan, the museum or Change of Guard</h2>
<p>These are separate bookings on the same website, with different gates.</p>
{tbl(['Visit','Days and time','Fee','Entry'],[
['Amrit Udyan','Season only; Tuesday – Sunday','Free','Gate No. 35'],
['Rashtrapati Bhavan main building','Tuesday – Sunday, 9.30 am – 4.30 pm, last entry 4 pm; closed on gazetted holidays','₹50; free under 8 years','Gate No. 38'],
['Rashtrapati Bhavan Museum','Tuesday – Sunday, 9.30 am – 5 pm, last entry 4 pm','₹50','Gate No. 30'],
['Change of Guard','Saturday; 8.30 – 9.30 am in the current instructions','₹50','Gate No. 38'],
])}
<p style="font-size:14px;">Sources: {x(I+'6abb9a444464b_instructiontovisitrb(wef01aug2026).pdf','main building rules (PDF)')}, {x(V+'visit/rashtrapati-bhavan-museum/x9','museum page')} and {x(I+'6b13ce5f8b208_instructiontovisitcog(wef7nov2026)_design.pdf','Change of Guard rules (PDF)')}, checked 19 December 2026.</p>
<ul>
<li><strong>No Change of Guard from 2 to 30 January 2027.</strong> The official site has posted this notice. The first Saturday after it is 6 February.</li>
<li><strong>Check the ceremony time.</strong> The web page still says 7 am, while the newer instructions say 8.30 am. Go by the time on your ticket.</li>
<li><strong>Museum:</strong> Phase II is closed until further notice; only Phase I is open.</li>
<li><strong>Main building:</strong> slots open seven days ahead, 60 visitors each. Phones and bags are not allowed inside, unlike the garden.</li>
</ul>
<h2>A one-day New Delhi plan with Amrit Udyan</h2>
<ol>
<li><strong>9.30 am:</strong> metro to Central Secretariat and the shuttle to Gate No. 35.</li>
<li><strong>10 am – 12 noon:</strong> Amrit Udyan.</li>
<li><strong>12.30 pm:</strong> lunch around Connaught Place.</li>
<li><strong>2.30 pm:</strong> {l('humayuns-tomb','Humayun&#8217;s Tomb')}. Until 21 March 2027 it needs an India Biennale Pass from ₹100 a day, not a normal ASI ticket.</li>
<li><strong>5.30 pm:</strong> {l('india-gate','India Gate')} at sunset.</li>
</ol>
<p>On a longer February trip, add the {l('surajkund-mela','Surajkund Mela')} (5–21 February 2027) or a day in Agra; see {l('delhi-to-agra-train','Delhi to Agra trains')} and remember that the Taj Mahal is closed on Fridays. Weather, fog and packing are in our {l('delhi-in-february','Delhi in February')} guide. Coming for 26 January? The garden will be shut, but our {l('republic-day-parade-tickets','Republic Day parade tickets')} page explains that booking. For tulips on a far bigger scale, look at the {l('tulip-garden-srinagar','Srinagar tulip garden')} in spring.</p>
<h2>The August–September season</h2>
<p>Amrit Udyan now has a second, shorter season. The 2026 Summer Annuals ran from 16 August to 15 September, 10 am to 6 pm, closed on Mondays, free and online only. Two days were kept back: 29 August for sportspersons and 5 September for teachers ({x(SUM,'press release')}). It is warm and humid then, and the spring flowers and tulips are not there. Dates for 2027 are not announced.</p>
<h2>FAQ: Amrit Udyan (Mughal Garden), Delhi</h2>
'''+'\n'.join(f'<h3>{q}</h3>\n<p>{a}</p>' for q,a in faq)+'\n'+lead("Delhi with Amrit Udyan, Delhi–Agra–Jaipur, or Delhi as the start of a Himachal or Kashmir trip. Price on request — costed quote in 24 hours.")+'\n'+f'''<p style="font-size:14px;">Name change: {x('https://www.tribuneindia.com/news/nation/president-renames-mughal-gardens-as-amrit-udyan-474443','The Tribune, January 2023')}. Cover photo: Bhartiavinash027, {x('https://commons.wikimedia.org/wiki/File:Central_fountain_at_Mughal_garden.jpg','CC BY-SA 4.0')}, via Wikimedia Commons.</p>
<script type="application/ld+json">'''+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)+'</script>'
open('amrit-udyan.html','w').write(c)
for q,a in faq: print(len(a.split()),q)
t=re.sub(r'(?s)<script.*?</script>','',c);print('words',len(re.sub(r'<[^>]+>',' ',t).split()))
for b in ['24/7','24x7','24×7','most trusted','guaranteed','No.1','verified driver']: assert b.lower() not in c.lower(),b
print(hashlib.sha256(c.encode()).hexdigest(), len(c.encode()))
import subprocess
for u in sorted(set(re.findall(r'href="(https?://[^"]+)"',c))):
    if 'wa.me' in u: continue
    print(subprocess.run(['curl','-sL','-o','/dev/null','-g','-m','40','-w','%{http_code}',u],capture_output=True,text=True).stdout,u[:130])
