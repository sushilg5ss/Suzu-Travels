import json, html, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Reis Magos Fort. Please plan my Goa trip for <dates>")
def lead(title):
    return f'''<div style="padding:20px;border-radius:14px;background:#FFF8E7;border:1px solid #E8D9A8;margin:24px 0">
<p><strong>{title}</strong></p>
<p>Tell us your dates, where you fly or train in from and how many of you are travelling. We send a day-by-day North + South Goa plan with hotels and a car, costed in writing within 24 hours. HP Tourism registered travel agent (<a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>).</p>
<p><a style="display:inline-block" href="{wa}">WhatsApp us</a> <a style="display:inline-block" href="https://suzutravels.com/himachal-tour-packages-quote/?dest=Goa">Get a costed Goa quote</a> <a style="display:inline-block" href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''

faqs = [
("What are Reis Magos Fort timings?",
 "Reis Magos Fort is open Tuesday to Sunday and closed on Mondays. Published hours differ: a February 2026 visitor report gives 9:30 am to 5 pm, while Incredible India (Government of India) lists 11 am to 5:30 pm. Plan to arrive between 11 am and 4:30 pm so both versions are covered, and check by phone before a long drive."),
("What is the Reis Magos Fort entry fee?",
 "Most travel guides checked in December 2026 print ₹50 for an Indian adult, with lower rates for children and a higher rate for foreign visitors and professional cameras. We could not find the fee on any official Goa government page, so treat ₹50 as a guide and keep small cash notes; phone photography is generally reported as free."),
("Is Reis Magos Fort open on Monday?",
 "No. Every source we checked, including the Government of India's Incredible India page and recent visitor reports, says the fort is closed on Mondays. If your only free day near Panaji is a Monday, see Fort Aguada (ASI, open daily 6 am to 6 pm) instead, and view Reis Magos from the outside or from a Mandovi river cruise."),
("How far is Reis Magos Fort from Panaji, Candolim and the airports?",
 "By road it is about 7 km from Panaji's Kadamba bus stand (15–20 minutes over the Mandovi bridges), 7 km from Candolim, 11 km from Calangute and Fort Aguada, 13 km from Mapusa, about 33 km from Mopa airport and 36 km from Dabolim airport. The nearest Konkan Railway stations are Karmali (19 km) and Thivim (23 km)."),
("Who built Reis Magos Fort and when?",
 "The Portuguese fortified the site in 1551, under Viceroy Afonso de Noronha, on a spot that had been an armed outpost of the Adil Shah of Bijapur. The present fort was rebuilt in 1707. It later served as a prison until 1993, and was restored from 2008 by the Government of Goa, INTACH and the UK-based Helen Hamlyn Trust before reopening to visitors in June 2012."),
("What is inside Reis Magos Fort?",
 "The restored fort is now a heritage and cultural centre. The upper halls hold a gallery of the Goan cartoonist Mario Miranda's work alongside maps and panels on Portuguese Goa. You also see the old solitary cells, cannon positions on the ramparts, the gateway arch and a 'death hole' used to pour hot oil on attackers, plus a wide view of the Mandovi and Panaji."),
("How much time do you need at Reis Magos Fort?",
 "One to one and a half hours is enough for the gallery, ramparts and cells, plus 15 minutes at Reis Magos Church at the foot of the hill. It pairs well with Panaji and a Mandovi sunset cruise on the same day, or with Fort Aguada and Candolim on the coastal side."),
]

body = f'''<p><strong>Reis Magos Fort is a restored Portuguese fort on the north bank of the Mandovi at Reis Magos (Verem, Bardez), about 7 km by road from Panaji. It is open Tuesday to Sunday and closed on Mondays; hours are listed as roughly 9:30 or 11 am to 5–5:30 pm. Most guides print ₹50 for an Indian adult. Inside: a Mario Miranda gallery, old cells and river views.</strong></p>

<p style="border-left:4px solid #D4AF37;padding:14px 18px"><strong>Quick answer (checked Dec 2026)</strong><br>Open: Tuesday–Sunday · <strong>closed Monday</strong><br>Hours: 9:30 am–5 pm (visitor report, Feb 2026) or 11 am–5:30 pm (Incredible India) — arrive 11 am–4:30 pm to be safe<br>Entry: about ₹50 Indian adult (travel guides; no official tariff online) · phone photos generally free<br>Time needed: 1–1.5 hours · Best light: late afternoon, October to March<br>Next door: Reis Magos Church (1550) · Feast of the Three Kings around 6 January</p>

{lead("Planning Goa this New Year or in January?")}

<img src="https://suzutravels.com/wp-content/uploads/2026/12/reis-magos-fort-goa-from-mandovi-river.webp" alt="Reis Magos Fort in Goa seen from the Mandovi river: laterite ramparts at the water's edge with whitewashed buildings on the green hill above" width="1280" height="725" loading="lazy">
<p><em>Reis Magos Fort from the Mandovi river. Photo: Rajib Ghosh, Wikimedia Commons, CC BY-SA 4.0.</em></p>

<h2>Reis Magos Fort timings and entry fee 2026-27</h2>
<p>Reis Magos is not an ASI monument, so there is no national ticket portal to check, and the Goa government has not put a tariff online that we could find. Here is what the sources say, side by side, so you know where the uncertainty sits.</p>
<table>
<thead><tr><th>Item</th><th>What sources say (checked Dec 2026)</th><th>How sure</th></tr></thead>
<tbody>
<tr><td>Days open</td><td>Tuesday to Sunday; closed every Monday</td><td>All sources agree, including Incredible India</td></tr>
<tr><td>Opening hours</td><td>9:30 am–5 pm (visitor report, Feb 2026; several travel guides) <em>or</em> 11 am–5:30 pm (Incredible India listing)</td><td>Conflicting — plan for 11 am–4:30 pm</td></tr>
<tr><td>Indian adult</td><td>₹50</td><td>Common to most travel guides; not on an official page</td></tr>
<tr><td>Child / student</td><td>₹20–25 reported</td><td>Varies by source</td></tr>
<tr><td>Foreign visitor</td><td>₹100–200 reported</td><td>Varies by source</td></tr>
<tr><td>Camera</td><td>Mobile phone usually free; DSLR / professional camera about ₹250 reported</td><td>Travel guides only</td></tr>
</tbody></table>
<p><strong>Honest notes:</strong> one popular travel portal shows a "2026 fee schedule" on a page dated January 2027, and one site that styles itself official is run by a third-party platform; we have not relied on either. Carry small notes in case the counter is cash-only. In August 2026 the old handicrafts building at Reis Magos was demolished to make way for a new facility for local artisans (The Goan, 10 Aug 2026), so expect some construction near the approach road.</p>

<h2>What to see at Reis Magos Fort</h2>
<h3>1. The ramparts and the view</h3>
<p>The fort climbs a laterite hillside straight out of the Mandovi, opposite Panaji. From the upper terraces you look across the river mouth to the capital, Miramar and the Kala Academy side, with fishing boats and casino ships moving below. Historians count positions for 33 guns on the walls; a few cannons sit on the bastions today. This is the photo most people come for.</p>

<h3>2. Mario Miranda gallery and history panels</h3>
<p>After restoration, the upper halls became a gallery of work by Mario Miranda, the Goan cartoonist whose crowded, funny street scenes are on cafés all over the state. Alongside are maps, prints and panels on the Portuguese period and the fort's own story. It is small, so 20–30 minutes is enough unless you love his drawings.</p>

<h3>3. Cells, gateway and the "death hole"</h3>
<p>Lower down are the old solitary cells from the decades when Reis Magos was a prison (it held inmates until 1993). Look up in the gateway passage for the "death hole", a glazed opening in the floor above the gate, signed as the slot used to shoot at or pour hot oil on attackers who had broken through.</p>
<img src="https://suzutravels.com/wp-content/uploads/2026/12/reis-magos-fort-entrance-arch-goa.webp" alt="Laterite stone arch of the Reis Magos Fort gateway in Goa with a carved crest above and a lantern hanging in the vaulted passage" width="800" height="1067" loading="lazy">
<p><em>Gateway arch of Reis Magos Fort. Photo: Vinayaraj, Wikimedia Commons, CC BY-SA 4.0.</em></p>

<h3>4. Reis Magos Church</h3>
<p>At the foot of the fort stands the Church of the Three Kings, built by the Franciscans in 1550 and described as the first church of Bardez. Its whitewashed façade faces the road and the river. The village's best-known day is the <strong>Feast of the Three Kings around 6 January</strong>, when the church and the road below the fort fill with people; if you visit that day, park early or come by taxi. More churches: <a href="https://suzutravels.com/old-goa-churches/">Old Goa churches guide</a>.</p>

<h2>A short history</h2>
<table>
<thead><tr><th>Year</th><th>What happened</th></tr></thead>
<tbody>
<tr><td>1493</td><td>Site is an armed outpost of the Adil Shah of Bijapur</td></tr>
<tr><td>1550</td><td>Franciscans build Reis Magos Church below the hill</td></tr>
<tr><td>1551</td><td>Portuguese fortify it under Viceroy Afonso de Noronha to guard the Mandovi</td></tr>
<tr><td>1707</td><td>Fort re-erected in its present form</td></tr>
<tr><td>Until 1993</td><td>Used as a prison</td></tr>
<tr><td>2007–2008</td><td>Agreement between the Government of Goa, INTACH and the Helen Hamlyn Trust; restoration starts (architect Gerard da Cunha)</td></tr>
<tr><td>June 2012</td><td>Reopened to the public as a heritage and cultural centre</td></tr>
</tbody></table>
<p>Sources: Wikipedia (Reis Magos), Deccan Herald travel feature, Incredible India, a February 2026 visitor report.</p>

<h2>How to reach Reis Magos Fort</h2>
<p>The fort is on the Betim–Verem road on the Bardez side of the river, just after you cross the Mandovi bridges from Panaji. Road distances below were calculated on the OpenStreetMap road network (OSRM) in December 2026; add time for Panaji traffic in the evening and on New Year week.</p>
<table>
<thead><tr><th>From</th><th>Road distance</th><th>Typical time</th></tr></thead>
<tbody>
<tr><td>Panaji (Kadamba bus stand)</td><td>about 7 km</td><td>15–20 min</td></tr>
<tr><td>Candolim</td><td>about 7 km</td><td>15 min</td></tr>
<tr><td>Calangute</td><td>about 11 km</td><td>20 min</td></tr>
<tr><td>Fort Aguada</td><td>about 10 km</td><td>20 min</td></tr>
<tr><td>Mapusa</td><td>about 13 km</td><td>20–25 min</td></tr>
<tr><td>Mopa (Manohar International) airport</td><td>about 33 km</td><td>45–60 min</td></tr>
<tr><td>Dabolim airport</td><td>about 36 km</td><td>45–60 min</td></tr>
<tr><td>Karmali railway station</td><td>about 19 km</td><td>30 min</td></tr>
<tr><td>Thivim railway station</td><td>about 23 km</td><td>35 min</td></tr>
<tr><td>Madgaon railway station</td><td>about 40 km</td><td>50–60 min</td></tr>
</tbody></table>
<p>There is a small parking area at the bottom; from there it is a short but steep walk up steps and ramps, so wear proper shoes. Taxis and app cabs from Panaji are easy; a scooter is the cheapest way if you are staying in Candolim or Calangute.</p>

<h2>Best time to visit and how to plan it</h2>
<p>October to March is the comfortable season; December and January are the busiest weeks and the dry, clear air gives the best views across the river. Go in the second half of the afternoon for softer light, but reach the gate by 4:30 pm. Avoid Mondays. In the monsoon (June to September) the laterite paths get slippery and views can be hidden by rain.</p>
<p><strong>Easy half-day combinations:</strong></p>
<ul>
<li><strong>River side:</strong> Reis Magos Fort and church (afternoon) → Panaji's Latin quarter → a <a href="https://suzutravels.com/mandovi-river-cruise/">Mandovi river sunset cruise</a> from the Santa Monica jetty.</li>
<li><strong>Coast side:</strong> Reis Magos (late morning) → <a href="https://suzutravels.com/fort-aguada/">Fort Aguada, lighthouse and jail museum</a> → Candolim or Sinquerim beach for sunset.</li>
<li><strong>Forts day:</strong> Reis Magos → Aguada → <a href="https://suzutravels.com/chapora-fort/">Chapora Fort</a> at sunset above Vagator.</li>
</ul>
<p>Visiting in January? Weather, crowds and the Three Kings feast are in our <a href="https://suzutravels.com/goa-in-january/">Goa in January guide</a>. For a full day-by-day plan, see the <a href="https://suzutravels.com/goa-itinerary-3-days/">Goa 3-day itinerary</a> and the <a href="https://suzutravels.com/goa-tourist-places/">24 best places to visit in Goa</a>.</p>

<h2>Reis Magos Fort FAQ</h2>
'''
for q,a in faqs:
    body += f"<h3>{html.escape(q, quote=False)}</h3>\n<p>{html.escape(a, quote=False)}</p>\n"
body += "\n" + lead("Want Reis Magos, Aguada and the Mandovi in one easy Goa trip?") + "\n"
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
body += '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
open('/home/claude/suzu-travels/.agent-tmp/reis-magos-fort.html','w',encoding='utf8').write(body)
import re
txt=re.sub(r'<script.*?</script>','',body,flags=re.S); txt=re.sub('<[^>]+>',' ',txt)
print("words",len(txt.split()))
for q,a in faqs: print(len(a.split()), q)
