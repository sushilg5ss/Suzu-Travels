import json, urllib.parse
WA = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Khardung La. Please plan my Ladakh trip for <dates>")
def cta(head):
    return f'''<div style="padding:18px;border:1px solid #d9c38a;background:#fbf6ea;border-radius:10px;margin:22px 0">
<p><strong>{head}</strong></p>
<p>Plan a Ladakh trip with Suzu — hotel + cab + guide, costed quote in 24 h. We build in the two acclimatisation days in Leh, sort the fee slips for Nubra and check the Khardung La road on the morning you cross.</p>
<p><a href="https://suzutravels.com/himachal-tour-packages-quote/?dest=Ladakh">Get a costed quote</a> &nbsp; <a href="{WA}">WhatsApp us</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p>
<p style="font-size:14px">Suzu Travels · HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022 (<a href="https://suzutravels.com/certificates/">certificates</a>)</p>
</div>'''
ext = lambda u,t: f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>'
faq = [
("Is Khardung La open now?", "Khardung La has no fixed winter closure: the Border Roads Organisation (Project Himank) keeps the Leh–Nubra road open through the year and clears it after snow. Traffic is stopped for hours or days after heavy snowfall — it happened even on 25 August 2025. We found no closure notice in the week to 4 December 2026; check with the Leh traffic police or your driver on the morning you cross."),
("What is the real height of Khardung La?", "The Leh district administration and the signboard at the top give 18,379 ft (5,602 m). Satellite and survey data put the pass at about 5,359 m (17,582 ft), which is the figure most reference sources now use. Either way it is about 1,850 m higher than Leh, so the altitude is serious even if the signboard number is generous."),
("Is Khardung La the highest motorable road in the world?", "No, not any more. The Border Roads Organisation has built higher roads in eastern Ladakh: Umling La at 19,024 ft holds a Guinness record, and on 4 October 2025 BRO said the new Likaru–Mig La–Fukche road crosses Mig La at about 19,400 ft. Khardung La is still one of the highest passes ordinary tourist cars cross every day."),
("Do I need a permit to go to Khardung La?", "Indian citizens do not need an Inner Line Permit, but Khardung and the Nubra valley are on the Leh district fee list, so pay the tourist fee (green fee, Red Cross Fund, wildlife fee) on lahdclehpermit.in and carry printed slips for the South Pullu and North Pullu checkpoints. Foreign nationals need a Protected Area Permit through a registered Leh travel agent."),
("How far is Khardung La from Leh and how long does it take?", "The pass is about 40 km from Leh by road (leh.nic.in; OpenStreetMap routing gives about 37 km from the main bazaar), usually 1.5–2 hours up with the checkpoint stop. Diskit in Nubra is about 112 km from Leh and Hunder about 120 km over the pass, roughly 4–5 hours with stops."),
("Can I go to Khardung La on the day I land in Leh?", "No. The Leh district administration requires all tourists arriving in Leh to spend at least 48 hours acclimatising before going to higher areas such as Khardung La and Pangong. Use the first two days for Leh town, rest and fee slips, then cross the pass on day three. Children, seniors and anyone with heart or lung problems should ask a doctor first."),
("How cold is Khardung La in December and January?", "There is no official weather station at the pass. Leh's IMD normals for December are about 4.5°C by day and −11.7°C at night, and the pass is about 1,850 m higher, so expect it to be well below freezing all day. Meteoblue's modelled averages for the pass in December are around −18°C by day and −31°C at night; wind makes it feel colder."),
]
faq_html = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q,a in faq)
ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}, ensure_ascii=False)

body = f'''<p><strong>Khardung La is open through the winter of 2026–27, with short closures after snowfall. The pass is 40 km north of Leh; the signboard says 18,379 ft (5,602 m), surveys put it at about 5,359 m. Indians pay the Ladakh tourist fee online, foreigners need a Protected Area Permit, and everyone must spend 48 hours in Leh first.</strong></p>

<p style="font-size:14px"><em>Last checked: 4 December 2026 — against leh.nic.in (Khardung La page and the 48-hour acclimatisation order), the Leh District Tourist Management System and BRO statements reported by The Tribune.</em></p>

<div style="padding:16px;border:1px solid #cfe0d6;background:#f3f9f5;border-radius:10px;margin:18px 0">
<p><strong>Quick answer</strong></p>
<ul>
<li><strong>Status (4 Dec 2026):</strong> no seasonal closure — kept open by BRO; traffic is stopped for hours or days after heavy snow. No closure notice found for the week to 4 Dec. Check on the morning you cross.</li>
<li><strong>Height:</strong> 18,379 ft / 5,602 m on the official board; about 5,359 m (17,582 ft) by survey.</li>
<li><strong>Distance:</strong> about 40 km from Leh, 1.5–2 hours up. Diskit (Nubra) about 112 km, Hunder about 120 km.</li>
<li><strong>Permit:</strong> Indians — no ILP, pay the tourist fee on lahdclehpermit.in; foreigners — Protected Area Permit via a Leh agent.</li>
<li><strong>Rule:</strong> at least 48 hours in Leh before going up (Leh district order).</li>
</ul>
</div>

{cta("Crossing Khardung La to Nubra this winter or next summer?")}

<h2>Khardung La status 2026–27</h2>
<p>Khardung La is not a seasonal pass like Zojila or Baralacha. The Leh–Khardung La–Nubra road is a lifeline for the Nubra and Shyok valleys and the Siachen sector, and the Border Roads Organisation's Project Himank keeps it open all year, clearing snow after each storm. Closures do happen: on 25 August 2025, for example, traffic was suspended after 24 hours of snowfall (Kashmir Life and The Kashmir Monitor, 25 Aug 2025), and winter storms can shut it for a day or more. Ice on the top section is common from November to March.</p>
<table>
<thead><tr><th>Date checked</th><th>Status</th><th>Source</th></tr></thead>
<tbody>
<tr><td>4 Dec 2026</td><td>Open (no closure notice found for 27 Nov–4 Dec); winter driving conditions near the top</td><td>News search + leh.nic.in; no official live road-status page online (the old leh.nic.in road-status link returns 404)</td></tr>
<tr><td>25 Aug 2025</td><td>Closed for snow clearance after heavy snowfall</td><td>Kashmir Life / The Kashmir Monitor (KNT)</td></tr>
</tbody>
</table>
<p><strong>How to check on the day:</strong> Leh has no official online road-status page at the moment, so ask your hotel or taxi driver the evening before — and look for Leh traffic police or Ladakh police posts. If the pass shuts while you are in Nubra, plan a spare day; the alternative Shyok road via Agham depends on its own condition and is not a sure bypass.</p>

<h2>Khardung La height: 5,602 m or 5,359 m?</h2>
<table>
<thead><tr><th>Figure</th><th>Metres</th><th>Feet</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Signboard / Leh district</td><td>5,602 m</td><td>18,379 ft</td><td>{ext("https://leh.nic.in/tourist-place/khardung-la-pass/","leh.nic.in Khardung La page")} (checked 4 Dec 2026)</td></tr>
<tr><td>Survey / satellite elevation</td><td>about 5,359 m</td><td>about 17,582 ft</td><td>Reference sources (e.g. Wikipedia, citing Lonely Planet and SRTM-based maps)</td></tr>
<tr><td>Leh town, for comparison</td><td>about 3,500 m</td><td>about 11,500 ft</td><td>Leh district</td></tr>
<tr><td>Umling La (eastern Ladakh)</td><td>—</td><td>19,024 ft</td><td>BRO, Guinness record (as reported by The Tribune, 4 Oct 2025)</td></tr>
<tr><td>Mig La (Likaru–Mig La–Fukche road)</td><td>—</td><td>about 19,400 ft</td><td>BRO statement, The Tribune, 4 Oct 2025</td></tr>
</tbody>
</table>
<p>So Khardung La is no longer the "highest motorable road in the world", but it is still one of the highest passes ordinary tourist cars cross every day — and the jump from Leh is about 1,850 m.</p>

<h2>Permit and fee for Khardung La</h2>
<table>
<thead><tr><th>Who</th><th>What you need</th><th>Checked at</th></tr></thead>
<tbody>
<tr><td>Indian citizens</td><td>No Inner Line Permit. Pay the Leh tourist fee (green fee + Red Cross Fund + wildlife fee) online for the Nubra circuit (Khardong, Khalsar, Diskit, Hunder, Turtuk…)</td><td>South Pullu (Leh side) and North Pullu (Nubra side) — carry 4–6 printed copies and ID</td></tr>
<tr><td>Foreign nationals / OCI</td><td>Protected Area Permit through a registered Leh travel agent</td><td>Same checkpoints, with passport copies</td></tr>
</tbody>
</table>
<p>Pay only on the official {ext("https://www.lahdclehpermit.in/","lahdclehpermit.in")} portal; it works out the total when you enter your route and days. Full rules, the circuit list and why we do not print fee amounts: <a href="https://suzutravels.com/ladakh-permit/">Ladakh permit 2026–27</a>.</p>

<h2>Weather at Khardung La by season</h2>
<table>
<thead><tr><th>Season</th><th>What to expect at the top</th><th>Leh for comparison (IMD normals)</th></tr></thead>
<tbody>
<tr><td>Dec–Feb</td><td>Well below freezing all day; ice on the road; closures after storms</td><td>Dec about 4.5°C day / −11.7°C night</td></tr>
<tr><td>Mar–Apr</td><td>Snow walls possible; frequent snow days</td><td>Warming but cold nights</td></tr>
<tr><td>May–Sep</td><td>Main tourist season; cold wind; snow possible even in August</td><td>Mild days</td></tr>
<tr><td>Oct–Nov</td><td>Freezing mornings, first heavy snows</td><td>Nov about 10.6°C day / −7.2°C night</td></tr>
</tbody>
</table>
<p>There is no official weather station on the pass. Meteoblue's modelled climate puts December at around −18°C by day and −31°C at night — treat that as a guide, not a reading. More detail: <a href="https://suzutravels.com/weather/leh/">Leh weather by month</a> and <a href="https://suzutravels.com/nubra-valley-weather/">Nubra valley weather</a>.</p>

<h2>Best time to cross within the day</h2>
<ul>
<li><strong>Leave Leh between 8 and 9 am.</strong> You reach the top by mid-morning, when the sun has softened the overnight ice and the wind is usually lighter than in the afternoon.</li>
<li><strong>Stay 15–20 minutes at the top.</strong> Photos, the café, then go down — headache and breathlessness build fast at 5,000+ m.</li>
<li><strong>Coming back from Nubra:</strong> start early so you cross before the afternoon wind and any evening snow.</li>
<li><strong>In winter:</strong> avoid starting before sunrise — the shaded bends near the top stay icy longest.</li>
</ul>

<h2>How to reach Khardung La</h2>
<table>
<thead><tr><th>From</th><th>Distance / time</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Leh airport (Kushok Bakula Rimpochee)</td><td>about 49 km to the top, 1.5–2 h</td><td>Nearest airport; daily flights from Delhi. Only reliable way into Ladakh in winter.</td></tr>
<tr><td>Leh main bazaar</td><td>about 37–40 km, 1.5–2 h</td><td>South Pullu checkpoint on the way up.</td></tr>
<tr><td>Diskit / Hunder (Nubra)</td><td>about 112 / 120 km from Leh over the pass, 4–5 h</td><td>North Pullu checkpoint on the Nubra side.</td></tr>
<tr><td>Nearest railheads</td><td>Srinagar (Kashmir line) or Jammu Tawi, then road to Leh</td><td>Srinagar–Leh road crosses <a href="https://suzutravels.com/zojila-pass/">Zojila</a>, which closes after heavy snow; see <a href="https://suzutravels.com/delhi-to-srinagar-train/">Delhi to Srinagar by train</a>.</td></tr>
</tbody>
</table>
<p>Inside Ladakh, sightseeing to Khardung La and Nubra runs in Ladakh-registered union taxis — see <a href="https://suzutravels.com/cabs/leh-taxi-service/">Leh taxi service</a> (Khardung La top-and-back and Nubra trips are charged at the union rate, sent before you pay). Distances: leh.nic.in and OpenStreetMap routing, checked 4 Dec 2026.</p>

<h2>Honest tips before you go</h2>
<ul>
<li><strong>48 hours in Leh first</strong> — it is an order of the Leh district administration, not just advice.</li>
<li><strong>Carry warm layers even in July</strong>, plus water and a snack; the café at the top may be shut in deep winter.</li>
<li><strong>Prepaid SIMs from outside J&amp;K/Ladakh do not work</strong>; postpaid works patchily.</li>
<li><strong>Two-wheelers:</strong> the top stretch can be muddy or icy; ride slowly and give way to army convoys.</li>
<li><strong>Pangong instead?</strong> Chang La on the Pangong road is about as high — see <a href="https://suzutravels.com/pangong-weather/">Pangong weather</a>.</li>
</ul>

<h2>Plan your Ladakh trip</h2>
<p>Most guests cross Khardung La on a 2-day Nubra loop inside a <a href="https://suzutravels.com/destination/leh-ladakh-tour-packages/">Leh Ladakh tour package</a>. Travelling from abroad? Read our <a href="https://suzutravels.com/india-tours/ladakh-trip-guide/">Ladakh trip guide for international travellers</a>. Prices are on request — costed quote in 24 hours.</p>

<h2>FAQ: Khardung La</h2>
{faq_html}

{cta("Want us to plan the Nubra trip over Khardung La?")}

<p style="font-size:13px"><em>Sources (checked 4 Dec 2026): {ext("https://leh.nic.in/tourist-place/khardung-la-pass/","leh.nic.in — Khardung La")}; {ext("https://leh.nic.in/48-hours-acclimatization-for-tourists-arriving-in-leh/","leh.nic.in — 48 hours acclimatisation")}; {ext("https://www.lahdclehpermit.in/","Leh District Tourist Management System")}; {ext("https://www.tribuneindia.com/news/defence/bro-constructs-worlds-highest-motorable-road-in-ladakh-surpasses-earlier-records/","The Tribune, 4 Oct 2025 (BRO, Mig La)")}; {ext("https://kashmirlife.net/heavy-snowfall-blocks-khardung-la-pass-traffic-suspended-402446/","Kashmir Life, 25 Aug 2025")}; IMD 1991–2020 normals for Leh; meteoblue modelled climate for Khardung La; OpenStreetMap (OSRM) routing. Road status changes daily — confirm on the day.</em></p>
<p style="font-size:13px">Photo: road to Khardung La, Ladakh — Vyacheslav Argenberg, {ext("https://commons.wikimedia.org/wiki/File:Khardung_La_(pass),_Mountain_road,_Ladakh,_North_India.jpg","Wikimedia Commons")}, CC BY 4.0.</p>

<script type="application/ld+json">{ld}</script>'''
open("khardung-la.html","w").write(body)
import re
txt=re.sub(r'<[^>]+>',' ',body.split('<script')[0]); print(len(txt.split()),'words')
for q,a in faq: print(len(a.split()), q)
