import json, hashlib, urllib.parse
WA = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Cabo de Rama Fort. Please plan my Goa trip for <dates>")
Q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Goa"

def cta(head, body):
    return f'''<div style="padding:20px;border-radius:14px;background:#FFF8E7;border:1px solid #E8D9A8;margin:24px 0">
<p><strong>{head}</strong></p>
<p>{body} HP Tourism registered travel agent (<a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>).</p>
<p><a style="display:inline-block" href="{WA}">WhatsApp us</a> <a style="display:inline-block" href="{Q}">Get a costed Goa quote</a> <a style="display:inline-block" href="tel:+917087488961">Call +91 70874 88961</a></p>
</div>'''

faq = [
("What are Cabo de Rama Fort timings?",
 "No official Goa government page lists hours. Published guides give 9 am to 5:30 pm (Outlook Traveller) or 9:30 am to 5:30 pm, all week (LBB). To be safe, arrive between 9:30 am and 4:30 pm. Because the gate is reported to close at 5:30 pm and the sun sets after 6 pm from December to March, you get late-afternoon light inside the fort, not the sunset itself."),
("Is there an entry fee for Cabo de Rama Fort?",
 "The Goa government's own page for the fort lists no fee. The only published figures we found are from an Outlook Traveller article last updated in 2022: ₹50 per adult, ₹25 per student, ₹10 on Sundays and holidays, and free for children under 8. Treat these as old figures, carry small cash notes, and expect the rate at the gate may differ."),
("How far is Cabo de Rama Fort from Palolem, Agonda and Margao?",
 "By road (OSRM routing, checked December 2026) the fort is about 14 km from Agonda (25 minutes), 20 km from Cavelossim, 24 km from Palolem (about 40 minutes), 27 km from Madgaon railway station, 59 km from Dabolim airport, 60 km from Panaji and 90 km from Mopa airport. There is no regular public transport to the gate, so come by taxi, hired car or scooter."),
("What is the history of Cabo de Rama Fort?",
 "Local legend says Lord Rama and Sita stayed on this headland during their exile, which gave the cape its name. The fort was held by the Soonda (Sonda) rulers and changed hands several times before the Portuguese took it in 1763. They armed it with 21 guns and added barracks, a commander's quarters and a chapel. It later housed a government prison until 1955 and was then largely abandoned."),
("Is the church inside Cabo de Rama Fort still used?",
 "Yes. The small whitewashed Church of St Anthony just inside the walls is still used by local people, according to the Goa government's tourism page and Wikipedia, and an annual feast is held there. Dress modestly and keep quiet near the church if a service is on, and do not climb on the cannons or the crumbling bastions around it."),
("Can you go down to the beach from Cabo de Rama Fort?",
 "A rough path drops from the fort's western side to a small pebble beach. One guide counts 80 to 90 uneven stone steps, while Outlook Traveller describes a loose, stony dirt path and advises staying clear. Go only in dry weather, in good shoes, with daylight to spare, and do not swim: the cove is unguarded and the sea off the cape can be rough."),
("Is Cabo de Rama Fort worth visiting?",
 "Yes, if you like quiet ruins and big sea views. It is far less crowded than Fort Aguada or Chapora, the cliff-top walls look along the South Goa coast, and the white St Anthony church makes a striking photo. Facilities are basic and parts of the walls are in poor repair, so plan one to one and a half hours and pair it with Agonda or Palolem the same day."),
]
faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q,a in faq)

html = f'''<p><strong>Cabo de Rama Fort is a cliff-top fort on Cape Rama in Canacona, South Goa, about 24 km by road from Palolem and 28 km from Margao. Legend links it to Lord Rama; the Portuguese took it in 1763. Guides list it as open about 9 or 9:30 am to 5:30 pm. Inside: the white St Anthony church, cannons and wide sea views.</strong></p>

<p style="border-left:4px solid #D4AF37;padding:14px 18px"><strong>Quick answer (checked Dec 2026)</strong><br>Where: Cola (Khola) village, Canacona taluka, South Goa · cliff-top on Cape Rama<br>Hours: about 9 am–5:30 pm (Outlook Traveller) or 9:30 am–5:30 pm, all week (LBB) — no official timing online<br>Entry: not listed by the Goa government; ₹50 adult / ₹25 student reported in 2022 — carry small cash<br>Time needed: 1–1.5 hours · Best months: November to March · Sunset Dec–Mar: about 6:10–6:45 pm (after the reported 5:30 pm closing)<br>Status: state protected monument; parts of the walls are in poor repair</p>

{cta("Planning South Goa this New Year or in January?", "Tell us your dates, where you fly or train in from and how many of you are travelling. We send a day-by-day North + South Goa plan with hotels and a car (Cabo de Rama, Agonda and Palolem in one day), costed in writing within 24 hours.")}

<img src="https://suzutravels.com/wp-content/uploads/2026/12/cabo-de-rama-fort-st-anthony-church.webp" alt="White St Anthony Church with blue trim inside Cabo de Rama Fort, a paved path and a green protected monument sign in front" width="1280" height="705" loading="lazy">
<p><em>St Anthony Church inside Cabo de Rama Fort. Photo: Ulhas deshmukh, Wikimedia Commons, CC BY-SA 4.0.</em></p>

<h2>Cabo de Rama Fort timings and entry fee 2026-27</h2>
<p>Cabo de Rama is a state monument, not an ASI site, so there is no national ticket portal, and the Goa government's page for the fort gives history but no hours or tariff. Here is everything we found, side by side, so you can see where the uncertainty is.</p>
<table>
<thead><tr><th>Item</th><th>What sources say (checked Dec 2026)</th><th>How sure</th></tr></thead>
<tbody>
<tr><td>Days open</td><td>All week (LBB)</td><td>One guide; no closing day reported anywhere</td></tr>
<tr><td>Opening hours</td><td>9 am–5:30 pm (Outlook Traveller, updated 2022) <em>or</em> 9:30 am–5:30 pm (LBB)</td><td>Opening time differs — plan for 9:30 am–4:30 pm</td></tr>
<tr><td>Indian adult</td><td>₹50 (Outlook Traveller, 2022)</td><td>Old figure, not on an official page</td></tr>
<tr><td>Student</td><td>₹25 (same source)</td><td>Old figure</td></tr>
<tr><td>Sundays and holidays</td><td>₹10 per person (same source)</td><td>Old figure</td></tr>
<tr><td>Children under 8</td><td>Free (same source)</td><td>Old figure</td></tr>
<tr><td>Parking, food, toilets</td><td>No official information; the fort sits at the end of a quiet village road</td><td>Carry water and snacks</td></tr>
</tbody></table>
<p><strong>Honest notes:</strong> the only fee table we could find is from 2022, so the rate at the gate may have changed — keep ₹10–₹100 notes. The gate is reported to shut at 5:30 pm, while the sun sets at about 6:10 pm in late December and 6:40 pm by March (our calculation for the fort's position). So inside the fort you get golden late-afternoon light rather than the sunset itself; arrive by 3:30 pm to enjoy it without rushing.</p>

<h2>Where Cabo de Rama Fort is</h2>
<p>The fort covers the top of Cape Rama (Cabo da Rama, "Cape of Rama"), a laterite headland that sticks out into the Arabian Sea between Cavelossim and Agonda. It stands at the end of Cola village in Canacona taluka — Wikipedia spells it Khola, and locals call the fort Kholgad. On the western side the land drops straight to the sea, which is why the walls give long views north along the Colva–Cavelossim coast and south towards Agonda.</p>

<img src="https://suzutravels.com/wp-content/uploads/2026/12/cabo-de-rama-fort-sea-front.webp" alt="Laterite walls of Cabo de Rama Fort overgrown with grass, looking over palm trees to a bay and green headland under monsoon clouds" width="1280" height="587" loading="lazy">
<p><em>View from the walls of Cabo de Rama Fort (monsoon). Photo: Thedoctor2619, Wikimedia Commons, CC BY-SA 4.0.</em></p>

<h2>What to see at Cabo de Rama Fort</h2>
<h3>1. The main gate and dry moat</h3>
<p>You enter over a deep, dry moat through the front wall, whose blackened laterite stone contrasts with the white church behind it. The approach is level and paved, and Outlook Traveller notes the entrance is wheelchair-accessible — the rest of the site is rough ground.</p>

<h3>2. Church of St Anthony</h3>
<p>Just inside the walls stands the small Capela de Santo António, whitewashed with blue trim. It is the one building in the fort that is still in regular use: local people come for services and an annual feast. It is the classic Cabo de Rama photo, especially in the warm light after 3 pm.</p>

<h3>3. Bastions and Portuguese cannons</h3>
<p>The Portuguese armed the fort with 21 guns. A few rusty cannons still sit on the crumbling turrets and bastions facing the sea. They make a good frame for photos, but do not stand on them or climb the broken walls — several sections are unstable.</p>

<h3>4. Old prison and observation post</h3>
<p>Behind the chapel is the old jail block. The fort housed a government prison until 1955; afterwards almost nothing stayed in use except an observation post used from time to time by scientists of the National Institute of Oceanography.</p>

<h3>5. Cliff-edge views and the springs</h3>
<p>Walk the western ramparts for the wide sea views that make the trip worthwhile. There are also two old springs or ponds within the compound, which some writers date to the Soonda period.</p>

<h2>Cabo de Rama Fort history in short</h2>
<table>
<thead><tr><th>Period</th><th>What happened</th></tr></thead>
<tbody>
<tr><td>Legend</td><td>Lord Rama and Sita are said to have stayed on the headland during their exile from Ayodhya — the origin of the name "Rama Kila", later Cabo de Rama</td></tr>
<tr><td>Before 1763</td><td>A Hindu-ruled fort under the Soonda (Sonda) kings; it changed hands several times between Hindu and Muslim rulers</td></tr>
<tr><td>1763</td><td>The Portuguese took it from the Raja of Sonda (Wikipedia says the raja handed over his territory in return for protection against Hyder Ali) and rebuilt it with 21 guns, barracks, a commander's quarters and a chapel</td></tr>
<tr><td>Later Portuguese period</td><td>Briefly occupied by British troops, according to the Goa government (no date given)</td></tr>
<tr><td>Until 1955</td><td>Used as a government prison</td></tr>
<tr><td>2021–22</td><td>A ₹2.9 crore restoration and beautification tender by the Goa Tourism Development Corporation was stopped after the Directorate of Archives and Archaeology raised ownership issues (Knocksense, Feb 2022)</td></tr>
<tr><td>Recent</td><td>Listed with Chapora as a protected site whose restoration is being handled by the Directorate of Archives and Archaeology; historians have flagged a collapsed wall (Herald Goa)</td></tr>
</tbody></table>
<p><strong>Note:</strong> the Goa government says the Portuguese "wrested" the fort from local rulers, while Wikipedia describes a surrender for protection. We show both because the sources differ.</p>

<h2>How to reach Cabo de Rama Fort</h2>
<p>There is no regular bus to the gate; the Goa government's page advises your own transport, along a quiet, bumpy road from Chinchinim off the highway towards Karwar. Road distances below are from OSRM routing, checked December 2026; real driving times are usually a little longer.</p>
<table>
<thead><tr><th>From</th><th>Road distance</th><th>Approx. time</th></tr></thead>
<tbody>
<tr><td>Agonda beach</td><td>14 km</td><td>25–30 min</td></tr>
<tr><td>Cavelossim</td><td>20 km</td><td>30 min</td></tr>
<tr><td>Canacona railway station</td><td>23 km</td><td>40 min</td></tr>
<tr><td>Palolem beach</td><td>24 km</td><td>40–45 min</td></tr>
<tr><td>Madgaon (Margao) railway station</td><td>27 km</td><td>35–40 min</td></tr>
<tr><td>Colva beach</td><td>32 km</td><td>40–45 min</td></tr>
<tr><td>Dabolim airport</td><td>59 km</td><td>1 hr 10 min</td></tr>
<tr><td>Panaji</td><td>60 km</td><td>1 hr 10 min</td></tr>
<tr><td>Mopa (Manohar International) airport</td><td>90 km</td><td>1 hr 45 min</td></tr>
</tbody></table>
<p>Most visitors come by taxi or a hired scooter from Agonda, Palolem or the Colva–Cavelossim belt. If you stay in North Goa, combine Cabo de Rama with a South Goa night rather than doing it as a long day trip — see our <a href="https://suzutravels.com/goa-itinerary-3-days/">3-day Goa itinerary</a>.</p>

<h2>Cabo de Rama beach below the fort</h2>
<p>From the fort's western side a rough path goes down to a small pebble cove, often called Cabo de Rama beach or Pebble Beach. Accounts differ: one guide counts 80–90 uneven stone steps, while Outlook Traveller describes a loose, stony dirt path and advises staying clear. Our advice: go down only in dry weather, in proper shoes, with at least an hour of daylight left; never in the monsoon; and do not swim, as the cove is unguarded.</p>

<h2>Best time to visit</h2>
<table>
<thead><tr><th>Months</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>November–February</td><td>Dry, clear views, pleasant afternoons — the best time; Christmas–New Year is busiest in South Goa</td></tr>
<tr><td>March–May</td><td>Hot and hazy by midday; go early morning or after 3:30 pm</td></tr>
<tr><td>June–September</td><td>Monsoon: green and dramatic (like the photo above) but slippery laterite and rough sea; skip the beach path</td></tr>
<tr><td>October</td><td>Post-monsoon greenery, fewer visitors</td></tr>
</tbody></table>
<p>Visiting this month? Our <a href="https://suzutravels.com/goa-in-january/">Goa in January guide</a> covers weather, crowds and events.</p>

<h2>A half-day South Goa plan with Cabo de Rama</h2>
<ul>
<li><strong>2 pm:</strong> leave Palolem or Agonda; lunch on the way.</li>
<li><strong>3 pm:</strong> Cabo de Rama Fort — church, bastions, western ramparts (1–1.5 hours).</li>
<li><strong>4:45 pm:</strong> leave before the reported 5:30 pm closing.</li>
<li><strong>5:30 pm:</strong> sunset back at Agonda beach (about 25 minutes away).</li>
</ul>
<p>For more forts, compare the ASI-run <a href="https://suzutravels.com/fort-aguada/">Fort Aguada</a>, the sunset favourite <a href="https://suzutravels.com/chapora-fort/">Chapora Fort</a> and the restored <a href="https://suzutravels.com/reis-magos-fort/">Reis Magos Fort</a> in North Goa. The full list of beaches, churches and day trips is in our <a href="https://suzutravels.com/goa-tourist-places/">Goa tourist places guide</a>, and if you are flying in from the capital, see <a href="https://suzutravels.com/goa-tour-package-from-delhi/">Goa tour package from Delhi</a> or our <a href="https://suzutravels.com/goa-tour-packages/">Goa tour packages</a>.</p>

<h2>Tips before you go</h2>
<ul>
<li>Carry water, a cap and small cash; there is little at the gate.</li>
<li>Wear shoes with grip — the ground is uneven laterite and grass.</li>
<li>Stay off the walls and cannons; parts of the fort are crumbling.</li>
<li>Respect the church: modest dress and quiet if a service is on.</li>
<li>Check opening hours locally before a long drive, especially on public holidays.</li>
</ul>

<h2>Cabo de Rama Fort FAQ</h2>
{faq_html}

<p><em>Sources checked December 2026: Government of Goa (goa.gov.in, Cabo de Rama Fort page); Wikipedia; Outlook Traveller ("Revisit Goan history through its forts", updated 2022); LBB Goa; Knocksense (25 Feb 2022); Herald Goa; Wikimedia Commons (state protected monument listing). Distances: OSRM routing. Sunset times: calculated for the fort's coordinates.</em></p>

{cta("Want Cabo de Rama, Agonda and Palolem without the planning?", "Send us your dates and group size. We plan South Goa with a hotel and a car for the day, costed in writing within 24 hours.")}

<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
'''
open('/home/claude/suzu-travels/.agent-tmp/cdr_post.html','w',encoding='utf-8').write(html)
import re
txt = re.sub(r'<script.*?</script>','',html,flags=re.S); txt=re.sub(r'<[^>]+>',' ',txt)
print('words', len(txt.split()))
for q,a in faq: print(len(a.split()), q)
print(hashlib.sha256(html.encode()).hexdigest(), len(html.encode()))
for b in ["24/7","24x7","guaranteed","most trusted","No.1","best DMC","verified"]:
    if b.lower() in html.lower(): print("BANNED", b)
