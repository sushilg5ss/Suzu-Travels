# Suzu Trip Planner — "Plan Your Trip" booking engine (planner-kit)

Owner: Sushil Kumar, Suzu Travels (suzutravels.com). Started 15 Oct 2026 with Claude.
Branch `planner` of `sushilg5ss/Suzu-Travels`, folder `planner-kit/`. This README is the spec; `agents/developer.md` is the daily agent's standing instructions.

## 1. Why (Sushil's idea, 15 Oct 2026)
After looking at MakeMyTrip, Sushil found the big hero video on the homepage "only for view" — it gives the visitor nothing to do. He wants a real booking engine instead:
- Guests **and travel agents** pick places (tours, cities, cabs, hotels, pilgrim / Mata tours) and **create and customise their own itinerary** — "Plan your trip / Create your itinerary".
- They **see it visually** while building: road map with the car route, day-by-day plan (HyperFrames-style motion).
- **Estimated prices**, kept on the **higher side of market** — real price, availability and discounts come from the Suzu team.
- **Download / share** the itinerary through a link. **Suzu does not store itineraries** — the plan lives inside the link.
- **Lead capture**: name + WhatsApp number before download / share / best price. The customer gets a custom itinerary, Suzu gets the lead, the team confirms dates and offers discounts.
- Not a one-day job: a dedicated developer agent improves it every day.

## 2. What exists (v0.1, 15 Oct 2026)
Two static files (since v0.5, 16 Oct 2026): `dist/plan-your-trip/index.html` (≈240 KB raw, ≈81 KB gzip; CSS + JS + places/rates/templates/km-matrix inline) and `dist/plan-your-trip/roads-geo.json` (≈460 KB road geometry, fetched after first paint — deploy BOTH together), to live at **https://suzutravels.com/plan-your-trip/** as `public_html/plan-your-trip/index.html` (static file → LiteSpeed serves it without PHP; WordPress has no page on that slug — 404 checked 15 Oct).

Booking-engine tabs (MakeMyTrip-style card on a light mountain hero):
1. **Holiday planner** — Starting from · Going to (search over places + ready ideas) · Start date · Travellers → *Plan my trip*.
2. **Yatra & Mata darshan** — ready pilgrim circuits (Himachal Shakti Peeth / Nau Devi, Vaishno Devi, Char Dham, Do Dham, Golden Temple…).
3. **Cabs** — from/to/one-way or round trip/car → instant fare estimate → book (lead) / WhatsApp.
4. **Hotels** — destination/check-in/nights/rooms/class → estimate → "Get hotel options" (lead) / "Make it a trip".

Workspace after *Plan my trip* (3 columns desktop, stacked + sticky price bar on phones):
- **Builder**: pickup/drop, ordered stops with nights (0 N = visit on the way, e.g. Jwala Ji darshan), ↑ move, × remove, add place (search) + "Near <last stop>" suggestions with km, *Best order* (nearest-neighbour + 2-opt), dates, adults/children/infants/rooms, hotel class (Standard/Deluxe/Super Deluxe/Luxury), meals (MAP/CP), car (auto by group size; SUV forced for Spiti/Lahaul/Ladakh/Chitkul), add-ons (price on request), **Travel agent box** (agency name/phone/email/markup %).
- **Route map**: animated SVG sketch built from real road geometry (OSRM/OpenStreetMap), numbered pins, "▶ Play my trip" drives a car along each day's road and highlights the day; "Real map" lazy-loads Leaflet 1.9.4 (cdnjs) + CARTO Voyager tiles.
- **Day-by-day plan**: km + realistic hill drive time (OSRM × 1.3 in hills), night stay, sights scheduled per day, "also possible", long-drive and season warnings (Chandratal/Kunzum/Manali–Leh Jun–Oct, Char Dham May–Oct).
- **Price card**: per adult + range + total, breakdown (private car incl. driver/tolls/parking, hotels, service & GST 5%), CTAs: *Get best price & availability* (lead), *Download itinerary (PDF)* (lead → print-to-PDF document), *Share link* (lead → link + WhatsApp/copy/native share), *Chat on WhatsApp*.
- **Agent mode**: price card shows Suzu B2B estimate and client price (+markup); PDF is branded with the agency (footer "Ground arrangements by Suzu Travels (DMC)"); *Client link* opens in client view: agency branding + client price only, no net, no mode switch, "Book with <agency>" WhatsApp button.

Leads (only when the page runs on suzutravels.com): POST `/wp-admin/admin-ajax.php`, `action=suzu_submit_landing_form`, fields `name, contact, email, destination, travel_date, message`; `destination` starts `TRIP PLANNER 🗺️ ` (`B2B AGENT 🧳 TRIP PLANNER 🗺️ ` in agent mode); message = full day plan + estimate + share link. Fires Google Ads lead `AW-17212172485/SPBwCPbf_9saEMXRs49A` and GA4 `generate_lead`. Honeypot field `website`. Same session never asked twice (sessionStorage `suzuTpLead`).

Share link: `#t=<base64url(JSON)>` — `{v:1,s,e,d,a,c,i,r,t,m,k,p:[[id,nights]],x,tp,g?,cv?}`. Nothing stored server-side. **Keep v:1 links working forever** (people save them); add `v:2` decoding if the format changes.

**Hindi UI (v0.8, 19 Oct 2026)**: `src/i18n.js` — 'हिं / EN' toggle, display-only (dictionary + pattern rules on the DOM, re-applied by a MutationObserver). Data, prices and the lead message stay English. When you add a new English UI string or warning, add its Hindi to `EX` / `RX` in `i18n.js` (`tools/collect_strings.js <url> <tpl ids>` lists visible strings).

## 3. Pricing engine (data/rates.json) — "higher side" by design
- **Car**: per-km rates and driver allowance identical to the live /cabs/ fare engine (`cab-kit/cabs_data.py` on branch `cabs`): sedan 12, Ertiga 14, Innova Crysta 19, Tempo 26, Urbania 36 ₹/km; ₹400/night (₹500 Tempo/Urbania). Billable km = max(actual drive + sightseeing km, 250 km × days; 150 km/day on Kashmir/Ladakh union days). Kashmir ×1.25 / Ladakh ×1.35 local-union factor. Tolls + parking ₹1.5/km.
- **Hotels**: per room-night, double, MAP, off-peak, by place class: metro 3,200 · Rajasthan city/heritage 3,600 · popular hill 3,800 · hill town 3,200 · remote/camps 3,600 · pilgrim town 2,400 · pilgrim city (Katra/Haridwar) 4,000 · Kashmir 4,400 · Ladakh 3,900 · Kodaikanal / Ooty 6,800 (v4.7, Ooty v4.8) · Mysuru 4,500 · Coorg 6,200 (v4.9) · Maheshwar 4,000 (v5.0) · Dwarka / Somnath 4,800 · Sasan Gir 5,600 (v5.1) · Shirdi 4,800 · Nashik 6,200 · Aurangabad 5,400 · Mumbai 8,500 (v5.2) · Tirupati 5,400 · Mahabalipuram 7,000 · Chennai 7,500 (v5.3) · Puri 6,500 · Bhubaneswar 6,800 (v5.4) · Pondicherry 6,500 (v5.5) · Hampi / Badami 5,400 (v5.8) · Statue of Unity 6,000 (v5.9) (rate audit 16 Oct 2026, `research/rates-sources.md`). Tier ×0.7 / 1.0 / 1.45 / 2.6 (remote capped ×1.8). Extra adult 35 %, child bed 25 %, CP ×0.88. **Peak ×1.25** on Suzu's own windows: 15 Mar–30 Jun, all October, 20 Dec–5 Jan.
- **Service** 10 % + **GST 5 %**; display range = total → total × 1.12; per adult = total ÷ (adults + ½ children).
- Calibration 16 Oct 2026 (after rate audit): same trip → ₹23,300/adult; Vaishno Devi template ₹9,300; Kashmir classic ₹22,300.
- Calibration 15 Oct 2026: Shimla–Manali 5N from Chandigarh, 2 adults, deluxe, Nov → ₹22,200/adult (sedan ₹21.3k + hotels ₹17k). The homepage "from ₹12,499" is a 4–6 person off-season rate; the planner estimate drops toward it as the group grows. **Never show a figure lower than the market; never call an estimate a quote.**
- Activities are never priced (Suzu rule: "Get Quote" / "price on request").

## 4. Data
- `data/places.py` — 153 places (v5.9: + Statue of Unity, Ekta Nagar — Gujarat, class sou 6,000, statue closed Mondays) (v5.8: + Hampi (Vijayanagara), Badami (Aihole & Pattadakal) — Karnataka heritage, class hampi 5,400, museums closed Fridays) (v5.7: + Chidambaram (Nataraja), Vellore (Sripuram Golden Temple) — Tamil Nadu, visit on the way) (v5.6: + Trichy hub (Srirangam), Thanjavur — Chola temples, Saraswathi Mahal closed Wednesdays) (v5.5: + Pondicherry, Tiruvannamalai — Tamil Nadu, Chennai hub) (v5.4: + Bhubaneswar hub, Konark, Puri — new region odisha) (v5.3: + Chennai hub, Mahabalipuram, Kanchipuram, Tirupati, Srikalahasti — new region andhra) (v5.2: + Mumbai hub, Nashik & Trimbakeshwar, Shirdi, Aurangabad — new region maharashtra; dated closures = DATED_CLOSED) (v5.1: + Ahmedabad and Rajkot hubs, Dwarka, Somnath, Sasan Gir — new region gujarat) (v5.0: + Indore hub, Ujjain, Omkareshwar, Maheshwar — new region mp) (v4.9: + Bengaluru hub, Mysuru, Coorg — new region karnataka) (v4.8: + Coimbatore hub, Ooty — class kodai) (v4.7: + Kodaikanal — Tamil Nadu hill station, class kodai 6,800) (v4.6: + Madurai hub, Rameswaram — Tamil Nadu; Kanyakumari now region tamilnadu) (v4.5: + Kanyakumari, Kumarakom) (v4.4: + Trivandrum hub, Kovalam, Varkala — South Kerala) (v4.3: + North Goa hub, South Goa) (v4.2: + Kochi hub, Munnar, Thekkady, Alleppey houseboat — Kerala) (v4.1: + Lachung — North Sikkim, Yumthang & Zero Point) (v3.9: + Siliguri hub, Gangtok, Pelling, Darjeeling — Sikkim & Darjeeling) (v3.8: + Jageshwar Dham, Dharchula, Gunji — Adi Kailash & Om Parvat) (v3.7: + Rajgir & Nalanda, Patna hub) (v3.6: + Bodh Gaya & Gaya, Bihar) (v3.5: + Lucknow hub) (v1.6: + Baltal, Amarnath base camp) (hubs, Himachal, Mata temples, Kashmir, Ladakh, Uttarakhand/Kumaon, Rajasthan, Agra–Mathura, Punjab) with Hindi names, class, open months, sights (name, extra km, note), tips.
- `data/roads.json` — OSRM road km + minutes for every pair, plus simplified road geometry (Google polyline) for 531 legs; missing pairs are drawn by chaining stored legs (Dijkstra) in the browser. To add ONE place without refetching everything: `python3 tools/patch_roads.py <id>` (v1.6). Homepage data re-sync: `python3 homepage/sync_data.py live.html out.html` (data-only, idempotent; `sync_engine.py` was a one-time patcher). Rebuild: `EXTRA_LEGS="a-b,..." python3 tools/fetch_roads.py` (OSRM demo server, polite; cache `data/.osrm_cache.json` is git-ignored).
- `data/templates.json` — 67 ready ideas (v5.9: + Statue of Unity & Sardar Sarovar Dam weekend, Ahmedabad round trip 3D/2N) (v5.8: + Hampi heritage weekend 3D/2N, Hampi – Badami – Aihole – Pattadakal 5D/4N, Bengaluru round trips) (v5.7: + Tirupati Balaji – Vellore Golden Temple – Tiruvannamalai, Chennai round trip; Chennai → Madurai trail now stops at Chidambaram) (v5.6: + Chola temples Trichy → Madurai 5D/4N, Pondicherry – Thanjavur – Srirangam – Madurai Chennai → Madurai 6D/5N) (v5.5: + Mahabalipuram – Pondicherry – Tiruvannamalai, Pondicherry & Auroville weekend, Chennai round trips) (v5.4: + Jagannath Puri & Konark, Bhubaneswar – Konark – Puri & Chilika, Bhubaneswar round trips) (v5.3: + Tirupati Balaji & Srikalahasti, Mahabalipuram – Kanchipuram – Tirupati, Chennai round trips) (v5.2: + Shirdi & Trimbakeshwar, Trimbakeshwar – Shirdi – Grishneshwar & Ellora, Mumbai round trips) (v5.1: + Dwarka & Somnath Rajkot round trip, Dwarka – Somnath – Gir Ahmedabad round trip) (v5.0: + Ujjain & Omkareshwar, Ujjain – Omkareshwar – Maheshwar & Mandu, Indore round trips) (v4.9: + Mysuru & Coorg round trip, Coorg – Mysuru – Ooty → Coimbatore) (v4.8: + Ooty & Kodaikanal hills, Coimbatore → Madurai) (v4.7: + Madurai – Kodaikanal – Rameswaram, Madurai round trip) (v4.6: + Madurai – Rameswaram – Kanyakumari temple tour → Trivandrum) (v4.5: + Kerala backwaters to Kanyakumari, Kochi → Trivandrum) (v4.4: + Kerala with Varkala & Kovalam, Kochi → Trivandrum) (v4.3: + Goa — North & South Goa beaches) (v4.2: + Kerala — Kochi, Munnar, Thekkady & Alleppey houseboat, Kochi round trip) (v4.1: + Sikkim with North Sikkim, Siliguri round trip) (v3.9: + Sikkim & Darjeeling, Siliguri round trip) (v3.8: + Adi Kailash & Om Parvat Yatra via Jageshwar, Kathgodam round trip) (v3.7: + Buddhist circuit Sarnath – Bodh Gaya – Rajgir & Nalanda → Patna) (v3.6: + Kashi – Sarnath – Bodh Gaya – Gaya) (v3.5: + Lucknow – Ayodhya – Prayagraj – Kashi) (v1.6: + Amarnath Yatra — Baltal route) (cat himachal / mata / pilgrim / honeymoon / kashmir / ladakh / uttarakhand / rajasthan) with links to the live package pages.

## 5. Build · test · deploy
```
python3 build.py                                   # -> dist/plan-your-trip/index.html (+ size, sha256)
(cd dist && python3 -m http.server 8765 &)
npm i playwright@1.49.1 --no-save
node tools/test_planner.js http://localhost:8765/plan-your-trip/ /tmp/tp   # desktop 1440 + Pixel 7, JSON report + screenshots
```
The test stubs `sendBeacon`, admin-ajax and `print` — it never sends a real lead. Pass = 0 page errors (the local favicon 404 is fine), no horizontal overflow, share link round-trips, PDF + lead fire, prices sane.
Deploy = cloud deployer on branch `deploy-static` (GitHub Actions + Hostinger API, no Chrome; see `agents/developer.md` §Deploy). Rolling backup: `public_html/plan-your-trip/index-previous.html`.

## 6. Hard business rules
- Phone/WhatsApp **+91 70874 88961** only; info@suzutravels.com; "HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022" (never "registered DMC").
- Booking terms exactly: small token advance locks the rate; balance before the trip; advance non-refundable; one date change within 6 months; Razorpay / bank / UPI.
- No invented ratings, reviews, "seats left", fake discounts or strike-through prices. Estimates are labelled estimates.
- Never name partner companies, vendors or transporters. No social posting.
- Light nature theme (never dark), `--nz-*` colours, Plus Jakarta Sans + Tiro Devanagari Hindi, transform/opacity animation only, `prefers-reduced-motion` respected, tap targets ≥ 44 px.

## 7. Roadmap — see BACKLOG.md
