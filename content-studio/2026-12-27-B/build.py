import json, html, urllib.parse

wa_text = urllib.parse.quote("Hi Suzu Travels, I read your guide on Purana Qila and want a Delhi / India plan for <dates>")
WA = f"https://wa.me/917087488961?text={wa_text}"

def cta(first=True):
    head = "Plan this trip with a local operator" if first else "Want Delhi done without the guesswork?"
    return f'''<div style="border:2px solid #0b6e4f;border-radius:10px;padding:16px 18px;margin:22px 0;background:#f3faf6">
<p style="margin:0 0 8px"><strong>{head}</strong></p>
<p style="margin:0 0 10px">We are a Himachal-based team that runs private India trips for travellers from abroad: a car and driver from your Delhi hotel, Purana Qila and Humayun's Tomb in one morning, and the rest of North India planned around your dates.</p>
<p style="margin:0"><a href="https://suzutravels.com/india-tours/delhi-tour/"><strong>See our private Delhi tour</strong></a> · <a href="{WA}">Message us on WhatsApp</a> (WhatsApp works internationally) · <a href="tel:+917087488961">Call +91 70874 88961</a> · <a href="mailto:info@suzutravels.com">info@suzutravels.com</a></p>
<p style="margin:8px 0 0;font-size:14px">HP Tourism registered travel agent, Reg. No. DTO-MND-11-243/2022 — <a href="https://suzutravels.com/certificates/">see our certificates</a>.</p>
</div>'''

faqs = [
 ("What is the entry fee for Purana Qila right now?",
  "Until 21 March 2027 you cannot buy a normal ASI ticket. Entry is by the India Biennale Pass: ₹100 (a little over US$1) for one day, ₹200 for three days, ₹400 for a week. The same pass also opens the Red Fort, Qutub Minar, Humayun's Tomb and seven other ASI monuments in Delhi, so one day pass can cover a full day of sightseeing."),
 ("What are Purana Qila's opening hours?",
  "During the Biennale (4 December 2026 to 21 March 2027) the official Biennale site lists Purana Qila as open 7:00 am to 9:00 pm, with some exhibitions running from 9:00 am. In normal times the fort keeps ASI hours, roughly sunrise to sunset. The small site museum inside is closed on Fridays. Check the Biennale venue page on the morning you go, because event days can change hours."),
 ("Which metro station is nearest to Purana Qila?",
  "Supreme Court station on the Blue Line (formerly called Pragati Maidan) is the closest, about 2 km away. From there take an auto-rickshaw down Mathura Road to the Bara Darwaza, the main western gate beside the Delhi Zoo entrance. Most visitors combine it with Humayun's Tomb by car or taxi instead, as the two are only about 3 km apart."),
 ("How long do I need at Purana Qila?",
  "Allow 60 to 90 minutes for the fort alone: the gates, the Qila-i-Kuhna Mosque, the Sher Mandal and a walk on part of the wall. During the Biennale you will want two to three hours, because the main exhibitions are spread across the grounds. Add another hour if you also visit the zoo next door."),
 ("Is the Purana Qila light and sound show running?",
  "Not that we could confirm. The evening show, Ishq-e-Dilli, ran in Hindi and English, but a local Delhi guide updated on 26 December 2026 reports it is closed for an upgrade with no restart date. If an evening show matters to you, check with ITDC or your hotel before planning around it."),
 ("Can you go boating at Purana Qila?",
  "There is a boating lake outside the fort walls on the Mathura Road side. Trials reopened it in mid-2025 at about ₹125–150 per person for a 20-minute pedal-boat ride, but we could not confirm whether boats are running this winter. Treat it as a bonus, not a reason to go, and ask at the lake."),
 ("Is Purana Qila worth visiting for a first-time visitor to Delhi?",
  "Yes, if you have a full day or more in Delhi. It is quieter than the Red Fort, its Sher Shah-era mosque is one of the finest early Mughal-period buildings in the city, and it sits next to Humayun's Tomb and Sunder Nursery. Until 21 March 2027 it is also the main venue of the India Biennale, which makes it unusually lively."),
]

faq_html = "".join(f"<h3>{html.escape(q)}</h3>\n<p>{a}</p>\n" for q, a in faqs)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

T = 'style="border:1px solid #ccc;padding:8px;text-align:left;vertical-align:top"'
TH = 'style="border:1px solid #ccc;padding:8px;text-align:left;background:#f1f1f1"'

body = f'''<p><strong>Purana Qila (the "Old Fort") is a 16th-century walled fort on Mathura Road in New Delhi, built mostly by Sher Shah Suri in the 1540s on the site of Humayun's city, Dinpanah.</strong> Until 21 March 2027 entry is by the India Biennale Pass (₹100 for one day, valid at 11 Delhi monuments), and the fort is the Biennale's main venue. Give it 1–3 hours and pair it with Humayun's Tomb, 3 km away.</p>

<div style="border-left:5px solid #0b6e4f;background:#f7f7f7;padding:14px 18px;margin:20px 0">
<p style="margin:0 0 6px"><strong>Quick answer (checked 27 December 2026)</strong></p>
<ul style="margin:0">
<li><strong>Ticket now:</strong> India Biennale Pass — ₹100 one day / ₹200 three days / ₹400 one week, same price for all nationalities, until 21 March 2027.</li>
<li><strong>Hours now:</strong> 7:00 am – 9:00 pm (official Biennale venue listing). Site museum closed Fridays.</li>
<li><strong>Getting there:</strong> Supreme Court metro (Blue Line), then about 2 km by auto-rickshaw to the Bara Darwaza on Mathura Road.</li>
<li><strong>Time needed:</strong> 60–90 minutes for the fort; 2–3 hours during the Biennale.</li>
<li><strong>Not confirmed this winter:</strong> the evening light and sound show and the boating lake.</li>
</ul>
</div>

{cta(True)}

<h2>What is Purana Qila, and why do foreign visitors skip it?</h2>
<p>Purana Qila is the oldest of Delhi's surviving forts that you can walk into today. The second Mughal emperor, Humayun, began a city called Dinpanah here in 1533. Seven years later he lost his throne to the Afghan ruler Sher Shah Suri, who rebuilt and finished the citadel in the 1540s. Humayun took Delhi back in 1555 and died the following January after falling on the stairs of his library inside these walls — the building you can still see, the Sher Mandal. His tomb, <a href="https://suzutravels.com/humayuns-tomb/">Humayun's Tomb</a>, stands 3 km to the south.</p>
<p>The site is far older than the fort. Tradition links this mound with Indraprastha, the capital of the Pandavas in the Mahabharata, and the Archaeological Survey of India (ASI) has dug here many times, most recently in 2022–23, finding layers of settlement that run back before the Mauryan period (around the 3rd century BCE). During the Biennale one of the exhibits, <em>Astitva</em>, is a live excavation you can watch.</p>
<p>Most international visitors skip Purana Qila because it is not on the standard Golden Triangle checklist. That is exactly why it is pleasant: wide lawns, few touts, and some of the best early Mughal-period architecture in Delhi without the Red Fort crowds.</p>

<h2>How much is the Purana Qila ticket in 2026–27?</h2>
<p>From 4 December 2026 to 21 March 2027 the ASI has suspended individual tickets at 11 Delhi monuments, including Purana Qila, the <a href="https://suzutravels.com/red-fort/">Red Fort</a>, Qutub Minar and Humayun's Tomb. Instead you buy one India Biennale Pass, which covers the monuments and the art shows inside them (Time Out Delhi, 7 December 2026; PIB, 3 December 2026). Passes are sold on the official Biennale website, through BookMyShow and District, and at counters at the venues.</p>
<table style="border-collapse:collapse;width:100%;margin:12px 0">
<tr><th {TH}>Period</th><th {TH}>What you pay</th><th {TH}>Hours</th><th {TH}>What else it covers</th></tr>
<tr><td {T}>4 Dec 2026 – 21 Mar 2027 (Biennale)</td><td {T}>Pass: ₹100 one day, ₹200 three days, ₹400 one week (season pass ₹3,000). One price for everyone.</td><td {T}>7:00 am – 9:00 pm per the Biennale venue page; some exhibitions 9:00 am – 10:00 pm</td><td {T}>Ten other ASI monuments in Delhi plus Biennale exhibitions</td></tr>
<tr><td {T}>From 22 Mar 2027 (normal ASI ticketing, unless extended)</td><td {T}>Separate ASI ticket; foreigners pay a higher rate than Indian and SAARC/BIMSTEC visitors. Published figures differ (about ₹20–30 Indian, ₹200–300 foreign) — confirm on the ASI online ticket site.</td><td {T}>Roughly sunrise to sunset</td><td {T}>Purana Qila only (site museum included or small extra)</td></tr>
</table>
<p>At around ₹88 to the US dollar (December 2026, approximate), the one-day pass costs a little over US$1. If you plan to see the Red Fort, Qutub Minar and Humayun's Tomb as well, the ₹200 three-day pass is the obvious buy. Fees and orders change — check the official site the week you travel.</p>

<h2>What is there to see inside Purana Qila?</h2>
<p>The fort walls run for roughly 2 km around an irregular oblong, with three big gates. You enter through the western <strong>Bara Darwaza</strong> (Big Gate), a red sandstone gateway with white marble inlay and small domed pavilions (chhatris — open pavilions on top of the walls). The <strong>Humayun Darwaza</strong> faces south towards the tomb, and the northern <strong>Talaqi Darwaza</strong> ("forbidden gate") is closed to visitors.</p>
<ul>
<li><strong>Qila-i-Kuhna Mosque (1541):</strong> Sher Shah's private mosque, five arched bays in red and buff sandstone with marble, black slate and carved calligraphy. Stand back on the lawn to see the façade; inside, look up at the arches. Remove shoes and cover shoulders and knees.</li>
<li><strong>Sher Mandal:</strong> a two-storey octagonal tower in red sandstone, used by Humayun as a library. It is fenced and you cannot climb it, but it is the spot where Mughal history nearly ended in 1556.</li>
<li><strong>The ramparts and stepwell:</strong> short stretches of wall give views over the lake, the zoo and towards the Supreme Court. A baoli (stepwell) sits near the mosque.</li>
<li><strong>Site museum:</strong> a small ASI gallery with pottery and finds from the excavations, from Painted Grey Ware to Mughal glazed tiles. Closed on Fridays.</li>
</ul>

<h2>What is on at Purana Qila during the India Biennale?</h2>
<p>The Ministry of Culture's India Biennale 2026 runs for 108 days, from 4 December 2026 to 21 March 2027, and PIB describes it as "anchored at Purana Qila". The fort hosts most of the headline shows: <em>Anant</em>, a 72-metre Mahabharata scroll from 1791; <em>Kingdom of Earth</em> by Subodh Gupta; <em>Sacred Waters</em> on Chhath Puja and Pind Daan from the Bihar Museum; <em>Charpai Sarai</em>; <em>Astitva</em>, the live dig; and the Student Biennale with 108 student works (PIB, 3 December 2026). Evening performances run on some dates, so the fort stays busy after dark for the first time in years.</p>
<p>Two practical notes. First, closures happen: the Biennale notice closed Purana Qila to visitors on 7 December 2026 for the opening, so check the venue page before you set off. Second, weekends draw Delhi families; go on a weekday morning for photographs without crowds.</p>

<h2>How do you get to Purana Qila?</h2>
<p>The fort is on Mathura Road, between India Gate and Nizamuddin, next to the Delhi Zoo (National Zoological Park). The entrance you want is the Bara Darwaza on the western side, close to the zoo's own gate.</p>
<ul>
<li><strong>Metro:</strong> Supreme Court station on the Blue Line (signs may still say Pragati Maidan), then about 2 km by auto-rickshaw; insist on the meter or agree a fare before you get in.</li>
<li><strong>Taxi or app cab:</strong> ask for "Purana Qila, Mathura Road". From Connaught Place it is around 5 km; from <a href="https://suzutravels.com/india-gate/">India Gate</a> about 2.5 km.</li>
<li><strong>Private car and driver:</strong> the easiest way to combine it with Humayun's Tomb, Sunder Nursery and Lodhi Garden in one morning without waiting for rides.</li>
</ul>

<h2>How do you fit Purana Qila into a day in Delhi?</h2>
<p>Purana Qila belongs to a tight cluster of sights in south-central Delhi. A simple morning that works well for first-time visitors:</p>
<ul>
<li><strong>8:00 am</strong> — Purana Qila while the light is soft and the lawns are empty (90 minutes, longer if you want the Biennale shows).</li>
<li><strong>10:00 am</strong> — Humayun's Tomb, 3 km south (covered by the same pass until 21 March 2027).</li>
<li><strong>11:30 am</strong> — <a href="https://suzutravels.com/sunder-nursery/">Sunder Nursery</a> next door for a walk and coffee (separate ticket).</li>
<li><strong>Afternoon</strong> — Lodhi Garden, or north to the Red Fort and Chandni Chowk if you have energy.</li>
</ul>
<p>Our longer list of <a href="https://suzutravels.com/places-to-visit-in-delhi/">places to visit in Delhi</a> has timings for 20 sights and a two-day plan, and the <a href="https://suzutravels.com/golden-triangle-tour/">Golden Triangle tour</a> page shows how Delhi joins up with Agra and Jaipur.</p>

<h2>When is the best time to visit Purana Qila?</h2>
<p>October to March is the comfortable season, with daytime highs around 20–30°C. December and January mornings can be foggy and smoggy; the fort is lovely in mist, but check the air-quality index and carry a mask if you are sensitive. April to June is hot (often above 40°C by midday), so go at opening time. The monsoon, July to September, turns the lawns green but brings sudden downpours. This winter has an extra reason to go: the Biennale ends on 21 March 2027.</p>

<h2>What should you know before you go?</h2>
<ul>
<li>Carry water and a hat; there is little shade between the gate and the mosque.</li>
<li>Dress modestly for the mosque and leave shoes at the steps.</li>
<li>Still photography is free; tripods and drones need permission.</li>
<li>The zoo next door is closed on Fridays and has its own ticket.</li>
<li>Food choices inside are limited, so eat before you go or at Sunder Nursery afterwards.</li>
</ul>

<h2>What this means for your trip</h2>
<p>If you are in Delhi before 21 March 2027, one ₹100 Biennale Pass gets you into Purana Qila, Humayun's Tomb and the Red Fort on the same day, with major art shows thrown in. Put Purana Qila first in the morning, follow it with Humayun's Tomb, and you will have seen two chapters of the same story — the emperor who lost and regained his empire, and the tomb his family built for him.</p>

<h2>Frequently asked questions</h2>
{faq_html}
{cta(False)}
<p style="font-size:14px;color:#555">Sources (checked 27 December 2026): Press Information Bureau, "India Biennale 2026" backgrounder, 3 Dec 2026; India Biennale official site (indiabiennale.culture.gov.in) venue listing; Time Out Delhi, 7 Dec 2026; local Delhi visitor guides updated Jan and Dec 2026 for boating and the light show. Rules and prices change — confirm on the official site before you go.</p>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
'''

open("/home/claude/suzu-travels/content-studio/2026-12-27-B/post.html", "w").write(body)
import re
txt = re.sub(r"<script.*?</script>", "", body, flags=re.S)
txt = re.sub(r"<[^>]+>", " ", txt)
print(len(txt.split()), "words")
