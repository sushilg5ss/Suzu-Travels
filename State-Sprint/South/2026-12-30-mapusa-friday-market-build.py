import json, urllib.parse
wa = "https://wa.me/917087488961?text=" + urllib.parse.quote("Hi Suzu Travels, I read your guide on Mapusa Friday Market. Please plan my trip for <dates>")
q = "https://suzutravels.com/himachal-tour-packages-quote/?dest=Goa"
faqs = [
("What are the Mapusa Friday market timings?",
 "The Friday market is a morning market. Farm tempos start unloading by about 5:30 am and the busiest, freshest hours are roughly 7 am to 11 am. Stalls keep trading into the afternoon, but the Mapusa Municipal Council publishes no official closing time, so do not plan to arrive late in the day if you want fish, bread or bananas."),
("Is Mapusa market open only on Friday?",
 "No. The Mapusa Municipal Market, built in 1960 with about 1,000 shops in five blocks, is open every day. Friday is the traditional weekly market day, when farmers and traders from North and South Goa and from other states set up along the roads around the market, so it is far bigger and busier than on other days."),
("What should I buy at Mapusa market?",
 "Buy what Goans buy: Goan chouriço (spiced pork sausage), dried fish and dry prawns, Goan bread (poee), Moira bananas, local chillies, spices and curry powders, home-made pickles and vinegar, bebinca, terracotta pots and cashew or toddy feni. Souvenirs and cloth from other states are also sold, but those you can find anywhere."),
("How far is Mapusa market from Calangute, Baga and Anjuna?",
 "By road the market is about 9 km from Calangute, Baga and Anjuna, about 11 km from Candolim, 14 km from Panaji and 21 km from Arambol (OpenStreetMap routing, checked December 2026). Allow 20 to 40 minutes on a Friday morning, when traffic and parking around the market slow everything down."),
("Is Mapusa Friday market the same as Anjuna flea market?",
 "No. Anjuna flea market is a Wednesday market on the beach side, aimed mostly at visitors, with clothes, jewellery and souvenirs. Mapusa on Friday is a working town market where Goan families buy fish, vegetables, sausages and bread. Many visitors do Anjuna on Wednesday and Mapusa on Friday in the same week."),
("Is there parking at Mapusa market on Friday?",
 "Parking is the hard part. In March 2025 the Mapusa Municipal Council said it planned pay parking around the fish market, taxi stand and nearby roads, and readers still complained about Friday traffic jams in May 2026. Come before 8 am, or take a taxi or bus and walk the last stretch."),
("When is the best time of year to visit Mapusa market?",
 "Any Friday from November to March is pleasant: dry, sunny and in season for fruit and fish. Christmas week and New Year are the busiest. Friday 1 January 2027 is New Year's Day, so expect fewer stalls and a later start that morning; normal Fridays follow on 8, 15, 22 and 29 January."),
]
faq_html = "".join(f"<h3>{a}</h3><p>{b}</p>" for a,b in faqs)
ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in faqs]}
lead = f'''<div style="padding:18px 20px;border:1px solid #d9c27a;border-radius:10px;background:#fffaf0;margin:22px 0"><p><strong>Planning Goa around a Friday?</strong> Tell us your dates and where you are staying. We plan the week so you catch Mapusa on Friday and Anjuna on Wednesday, with hotel, airport transfer and a car for the day. Costed quote in 24 hours. Weekend Goa 2N/3D from ₹8,499 (<a href="https://suzutravels.com/packages/weekend-goa-tour-package/">see the package</a>); other plans price on request.</p><p><a href="{wa}">WhatsApp us</a> &nbsp; <a href="{q}">Get a free quote</a> &nbsp; <a href="tel:+917087488961">Call +91 70874 88961</a></p></div>'''
html = f'''<p><strong>Mapusa Friday market is Goa's big weekly town bazaar, held every Friday in and around the Mapusa Municipal Market in North Goa, about 9 km inland from Calangute and Anjuna. Go early: farm tempos unload by about 5:30 am and the best hours are roughly 7–11 am. Entry is free. Buy Goan chouriço, dried fish, poee bread, Moira bananas, spices and feni.</strong></p>
<p><em>Last checked: 30 December 2026. History and size of the market from Wikipedia and The Goan (September 2025); goods, landmarks and the Milagres feast from the Government of Goa's Mapusa page (goa.gov.in); early-morning timings and vendors from Gomantak Times reports (2022, 2023); parking and vending rules from The Goan (March and June 2025, May 2026); road distances from OpenStreetMap routing. Suzu Travels is an HP Tourism registered travel agent, <a href="https://suzutravels.com/certificates/">Reg. No. DTO-MND-11-243/2022</a>.</em></p>
<div style="padding:18px 20px;border:1px solid #cfe3d8;border-radius:10px;background:#f4faf6;margin:22px 0"><p><strong>Quick answer</strong></p><ul>
<li><strong>Day:</strong> every Friday (the covered municipal market is open on other days too)</li>
<li><strong>Timings:</strong> morning market — vendors set up from about 5:30 am; best 7–11 am; thins out in the afternoon (no official closing time published)</li>
<li><strong>Entry:</strong> free</li>
<li><strong>Where:</strong> Mapusa Municipal Market and the roads around it, Mapusa town, Bardez taluka, North Goa</li>
<li><strong>Distance:</strong> about 9 km from Calangute, Baga and Anjuna; 14 km from Panaji; 10 km from Thivim railway station</li>
<li><strong>Buy:</strong> chouriço, dried fish, poee, Moira bananas, chillies, spices, pickles, bebinca, terracotta, feni</li>
<li><strong>Next Fridays:</strong> 1 January 2027 (New Year's Day — quieter), then 8, 15, 22 and 29 January</li>
</ul></div>
{lead}
<figure><img src="https://suzutravels.com/wp-content/uploads/2026/12/mapusa-municipal-market-entrance.webp" alt="Orange-pillared entrance of the Mapusa Municipal Market, Goa, with its name in white letters, strings of decorative lights and a carved panel inside" width="1280" height="960" loading="lazy" /><figcaption>The main entrance of the Mapusa Municipal Market. Photo: Fredericknoronha, CC BY-SA 4.0, via Wikimedia Commons</figcaption></figure>
<h2>What is the Mapusa Friday market?</h2>
<p>Mapusa (say "Ma-poo-sa"; Mapuçá in Portuguese times) is the headquarters town of Bardez taluka and the market town for the North Goa beach belt — the Government of Goa calls it "mainly a market town" for Calangute, Candolim, Anjuna and Baga. Friday has been its market day for generations. "Come Friday morning," the state's Mapusa page says, "the whole town has a lively look when the famous weekly Friday Market begins."</p>
<p>At the centre is the Mapusa Municipal Market, built in 1960 and described as the first planned market in Goa. It has five blocks with about 1,000 shops (Wikipedia gives "1060+"), so it is open every day for fish, vegetables, groceries and gold. On Friday the market spills out: farmers from North and South Goa bring vegetables, fruit and chillies, women from nearby villages sell bananas and flowers, and traders from other states lay out cloth and souvenirs along the roads. Gomantak Times met sellers who had left Canacona, in the far south, at 4:30 am to be there.</p>
<p>This is not a tourist bazaar. It is where Goan families do their weekly shopping, which is exactly why it is worth a morning.</p>
<h2>Mapusa Friday market timings</h2>
<table><thead><tr><th>Time on Friday</th><th>What happens</th></tr></thead><tbody>
<tr><td>From about 1 am</td><td>Bakers start the day's Goan bread (poee) for the market (Gomantak Times, 2022)</td></tr>
<tr><td>By about 5:30 am</td><td>Tempos from village farms unload vegetables, fruit and chillies (Gomantak Times, 2023)</td></tr>
<tr><td>About 7–11 am</td><td>Best time: everything fresh, fish market in full swing, still bearable heat</td></tr>
<tr><td>Midday – afternoon</td><td>Crowds and heat peak, then roadside sellers start to pack up; shops inside keep their own hours</td></tr>
</tbody></table>
<p><strong>Honest note:</strong> the Mapusa Municipal Council does not publish official hours for the Friday market, and we found no government notice with a closing time (checked 30 December 2026). The early-morning times above are from vendors quoted in news reports. Shops inside the market keep their own hours.</p>
<h3>Friday dates, January–March 2027</h3>
<table><thead><tr><th>Month</th><th>Fridays</th><th>Note</th></tr></thead><tbody>
<tr><td>January 2027</td><td>1, 8, 15, 22, 29</td><td>1 January is New Year's Day — fewer stalls, later start</td></tr>
<tr><td>February 2027</td><td>5, 12, 19, 26</td><td>Carnival month in Goa — see <a href="https://suzutravels.com/goa-carnival/">Goa Carnival dates</a></td></tr>
<tr><td>March 2027</td><td>5, 12, 19, 26</td><td>26 March is Good Friday (Easter is 28 March) — expect a quieter day</td></tr>
</tbody></table>
<h2>What to buy at Mapusa market</h2>
<table><thead><tr><th>Buy</th><th>Why it is worth it</th></tr></thead><tbody>
<tr><td>Goan chouriço</td><td>Strings of spiced, vinegar-marinated pork sausages — the market's most famous product. Mapusa has traditional sausage units nearby.</td></tr>
<tr><td>Dried fish and dry prawns</td><td>A whole "fish street" of dried fish (Wikipedia); pack it airtight for the flight</td></tr>
<tr><td>Fresh fish</td><td>Mackerel (bangda) and the day's catch in the fish market — look, even if you do not buy</td></tr>
<tr><td>Goan bread (poee, pão)</td><td>Baked overnight and sold warm in the morning</td></tr>
<tr><td>Moira bananas</td><td>Long local bananas from the nearby village of Moira, sold by village women</td></tr>
<tr><td>Chillies, spices, curry powders</td><td>Local chillies, tamarind, cardamom and ready masalas for xacuti and recheado</td></tr>
<tr><td>Pickles, vinegar, sweets</td><td>Home-made pickles, coconut-toddy vinegar and bebinca, the layered Goan cake</td></tr>
<tr><td>Terracotta and cane</td><td>Clay pots, cane baskets and coconut-shell craft</td></tr>
<tr><td>Feni</td><td>Cashew and toddy feni are sold in the town's liquor shops; check your state's limit for carrying liquor home</td></tr>
<tr><td>Flowers</td><td>Marigold and tuberose garlands and venis for the hair</td></tr>
</tbody></table>
<p><strong>Prices:</strong> there is no price list. Everything is sold by the piece, the string or the kilo, and bargaining is normal for cloth and souvenirs, less so for food. We do not print rates we cannot check.</p>
<h2>How to reach Mapusa market</h2>
<p>Mapusa lies on the Mapusa river, about 13 km north of Panaji (Government of Goa). The market is in the middle of town.</p>
<table><thead><tr><th>From</th><th>Road distance</th><th>Friday-morning time</th></tr></thead><tbody>
<tr><td>Calangute</td><td>about 9 km</td><td>20–35 min</td></tr>
<tr><td>Baga</td><td>about 9 km</td><td>20–35 min</td></tr>
<tr><td>Anjuna</td><td>about 9.5 km</td><td>20–35 min</td></tr>
<tr><td>Candolim</td><td>about 11 km</td><td>25–40 min</td></tr>
<tr><td>Thivim railway station</td><td>about 10 km</td><td>20–30 min</td></tr>
<tr><td>Panaji</td><td>about 14 km</td><td>25–40 min</td></tr>
<tr><td>Mopa airport (GOX)</td><td>about 19 km</td><td>30–45 min</td></tr>
<tr><td>Arambol</td><td>about 21 km</td><td>35–50 min</td></tr>
<tr><td>Old Goa</td><td>about 22 km</td><td>35–50 min</td></tr>
</tbody></table>
<p><em>Distances: OpenStreetMap routing to the market, checked 30 December 2026. Times are our estimate for Friday traffic, not the routing figure.</em></p>
<p><strong>Parking:</strong> this is the weak point. In March 2025 the council said it planned pay parking at the fish market area, the taxi stand and nearby roads, with the fish-market entrance a no-parking zone (The Goan). A reader's letter in May 2026 still described "traffic congestion every Friday". Arrive before 8 am, or come by taxi, scooter or bus and walk.</p>
<p><strong>Street vending rules:</strong> after a dispute in June 2025 the council allowed 17 local vendors near the Shakuntala statue at the market entrance only on Fridays and during big festivals such as Ganesh Chaturthi, Diwali and Christmas (The Goan). So the roadside market really is a Friday thing.</p>
<h2>Tips for your visit</h2>
<ul>
<li><strong>Go early and eat late.</strong> Shop from 7 am, then have breakfast in town.</li>
<li><strong>Carry cash in small notes.</strong> Roadside sellers deal mostly in cash.</li>
<li><strong>Bring a cloth bag</strong> and a cooler bag if you buy fish or sausages.</li>
<li><strong>Wear closed shoes</strong> — the fish market floor is wet.</li>
<li><strong>Ask before you photograph</strong> vendors, especially the women selling bananas and flowers.</li>
<li><strong>Watch your phone and wallet</strong> in the Friday crowd.</li>
</ul>
<h2>Combine Mapusa with nearby places</h2>
<p><strong>Same morning:</strong> the Church of Our Lady of Miracles (St Jerome's), about 2 km east of the market, first built in 1594 and last rebuilt in 1961; its feast falls on the 16th day after Easter, so mid-April in 2027. The Shree Dev Bodgeshwar temple sits on the edge of town among rice fields.</p>
<p><strong>Afternoon:</strong> drive 10 km west to <a href="https://suzutravels.com/chapora-fort/">Chapora Fort</a> for sunset over Vagator, or south to Panaji's <a href="https://suzutravels.com/fontainhas/">Fontainhas Latin quarter</a>.</p>
<p><strong>Same week:</strong> Wednesday is <a href="https://suzutravels.com/anjuna-flea-market/">Anjuna flea market</a> (and the status of Arpora's Saturday night market). For a full plan see our <a href="https://suzutravels.com/goa-itinerary-3-days/">3-day Goa itinerary</a>, the weather and events in <a href="https://suzutravels.com/goa-in-january/">Goa in January</a>, and the 24 <a href="https://suzutravels.com/goa-tourist-places/">best places to visit in Goa</a>.</p>
<h2>Mapusa Friday market: FAQ</h2>
{faq_html}
{lead}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
open("mapusa.html","w").write(html)
import re; t=re.sub("<[^>]+>"," ",html.split('<script')[0]); print(len(t.split()), "words", len(html), "bytes")
