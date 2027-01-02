# Festival windows used by the planner (crowd notes, not pricing)

Checked 17 Oct 2026. Pricing is NOT changed by these windows — Sharad Navratri falls in the October peak and Chaitra Navratri in the 15 Mar–30 Jun peak (rates.json `peak`), so estimates already carry ×1.25.

| Festival | Dates | Source |
|---|---|---|
| Sharad Navratri 2026 | 11–20 Oct 2026 (Ghatasthapana → Vijayadashami) | rampuri.com "Navratri 2026 Dates: Ghatasthapana to Dussehra (Oct 11-20)" https://rampuri.com/navratri-durga-puja-2016-dates/ |
| Chaitra Navratri 2027 | 7–15 Apr 2027 (Pratipada → Ram Navami) | Drik Panchang https://www.drikpanchang.com/navratri/chaitra-vasant-navratri-dates.html?year=2027 |
| Sharad Navratri 2027 | 30 Sep 2027 start (Pratipada) → ~9 Oct 2027 Vijayadashami (end assumed +9 days) | ishvaram.com https://ishvaram.com/navratri-2027/ |

Mata temples flagged: Naina Devi, Chintpurni, Jwala Ji, Kangra (Brajeshwari), Chamunda, Katra (Vaishno Devi; RFID yatra registration note).
TODO next year: add Chaitra 2028 / Sharad 2028 from Drik Panchang; Shravan Ashtami melas (Naina Devi, Chintpurni) once verified.

## Weekly closed days of sights (v1.5, checked 26 Oct 2026)
The day planner never schedules these on their closed day (data: `CLOSED_DAYS` in `data/places.py`); if the stay has no other day, it warns.
| Sight | Closed | Source |
|---|---|---|
| Akshardham, Delhi | Monday | https://akshardham.com/?p=9 (visitor information: closed every Monday) |
| Viceregal Lodge (IIAS), Shimla | Monday + national holidays | https://iias.ac.in/for-tourists/ |
| Bhuri Singh Museum, Chamba | Monday + gazetted holidays | https://www.bhurisinghmuseumchamba.in/visit/ |
| Virasat-e-Khalsa, Anandpur Sahib | Monday | already in data name (closed Mondays) |
Taj Mahal Friday keeps its own warning (unchanged).

## Amarnath Yatra (added 27 Oct 2026, v1.6)
- 2026 Yatra ran 3 Jul – 28 Aug 2026 (57 days) under the Shri Amarnathji Shrine Board (SASB): https://www.freepressjournal.in/lifestyle/amarnath-yatra-2026-when-will-the-holy-pilgrimage-begin-how-to-do-advance-registration-routes-dates-timings-everything-you-need-to-know
- Registration (2026): from 15 Apr at 550+ bank branches, first-come per-route daily quota, Aadhaar biometric, permit names route + date; age 13–70; no pregnancy beyond 6 weeks; valid health certificate from an authorised institution — All India Radio News: https://www.newsonair.gov.in/advance-registration-for-amarnath-yatra-to-begin-from-april-15
- Suzu's own guide https://suzutravels.com/pilgrimage-tours/amarnath-yatra/ (checked 25 Oct 2026): 2027 dates not announced, Baltal ~14 km short & steep, Pahalgam ~32 km 3–4 days, no helicopter in 2026 (no-fly zone) → planner never promises a helicopter.
- Planner: place `baltal` (months Jul–Aug, class remote/camps), template `amarnath-baltal` (Jammu → Srinagar 1N → Baltal 2N → Srinagar 1N → Jammu). Update the 'July–August window / 2027 dates not announced' text in planner.js + i18n.js RX once SASB announces 2027 dates.

## Amarnath Yatra — Pahalgam (traditional) route (added 2026-10-28, v1.7)
- Shri Amarnathji Shrine Board, Traditional Route: https://www.jksasb.nic.in/traditional_route.html (read 28 Oct 2026) — Jammu–Pahalgam 315 km by road; Pahalgam → Chandanwari 16 km (mini buses); trek Chandanwari → Pissu Top → Sheshnag (night 2) → Mahagunas Pass 4,276 m (4.6 km climb) → Panchtarni 3,657 m (night 3) → Holy Cave; after early darshan return the same day. Planner: Pahalgam 1N, Chandanwari stop = 2 trail nights (Sheshnag, Panchtarni camps), cave darshan + walk down to Baltal (~14 km, Baltal route length) while the car goes round via Srinagar (OSRM Chandanwari–Baltal 203 km).

## Kashi – Prayagraj – Ayodhya (added 2026-10-29, v1.8)
- Places `varanasi` (hub, pilgrim_city), `prayagraj` (temple, metro class), `ayodhya` (temple, pilgrim_city); OSRM legs via `tools/patch_roads.py` (Varanasi–Prayagraj 123 km, Prayagraj–Ayodhya 167 km, Ayodhya–Varanasi 209 km).
- Drive time: OSRM gives ~84 km/h on these highways — far too fast; planner uses ×1.6 for legs touching these three (→ ~2.5 h / ~3 h / ~4 h, in line with Google Maps typical times checked 29 Oct 2026).
- Ram Mandir, Ayodhya: phones/bags/electronics not allowed inside, lockers at entry — https://www.outlooktraveller.com/News/planning-a-visit-to-the-ram-mandir-in-ayodhya-read-this-first
- Anand Bhawan, Prayagraj: open Tue–Sun (closed Mondays) — https://www.incredibleindia.gov.in/en/uttar-pradesh/prayagraj/anand-bhawan (added to CLOSED_DAYS)
- Kashi Vishwanath: phones/bags not allowed inside, lockers near gates (temple trust rule, shrikashivishwanath.org). Magh Mela at Sangam Jan–Feb (crowds, diversions).

## Bodh Gaya & Gaya (v3.6, 2 Dec 2026)
- Mahabodhi Temple ~5 AM–9 PM; mobile phones deposited at the counter (camera fee separate) — https://tourism.bihar.gov.in/en/destinations/gaya/mahabodhi-temple , https://www.lonelyplanet.com/pois/1152213 (checked 2 Dec 2026).
- Road: OSRM Varanasi–Bodh Gaya 248 km / 178 min → ×1.6 plains factor (EUP) ≈ 4¾–5 h (NH19 via Aurangabad). Gaya airport (GAY) ≈ 7 km from Bodh Gaya.
- Pitru Paksha (Sep–Oct) = Gaya pind daan rush; Dec–Jan = international Buddhist pilgrim season.

## Rajgir & Nalanda + Patna (v3.7, 3 Dec 2026)
- Bihar Tourism — Nalanda / Rajgir destinations and Vishwa Shanti Stupa: https://tourism.bihar.gov.in/en/destinations/nalanda , https://tourism.bihar.gov.in/en/destinations/nalanda/vishwa-shanti-stupa ; Rajgir ropeway (BSTDC): https://bstdc.bihar.gov.in/ropewayrajgir
- Bihar Museum, Patna: closed Mondays — https://www.biharmuseum.org/visit/
- Road: OSRM Bodh Gaya–Rajgir 84 km / 65 min, Rajgir–Patna 98 km / 78 min, Bodh Gaya–Patna 115 km, Varanasi–Patna 245 km → ×1.6 plains factor (EUP) ≈ 1.5 h / 2 h / 2.5 h / 5 h. Nalanda ruins ≈ 12 km from Rajgir.
- Hotel class: rajgir = pilgrim_city (₹4,000 base, higher side of 3★ Rajgir listings); patna = metro.

## Adi Kailash – Om Parvat yatra (Pithoragarh) — checked 4 Dec 2026 (v3.8)
- 2026 season: Jolingkong Shiva temple gates opened 1 May; online ILP processing from 28 Apr; ILP issued by the Dharchula Tehsil office via the district portal — https://english.hindusthansamachar.in/Encyc/2026/4/22/UK-Adi-Kailash-Pilgrimage-.php (22 Apr 2026)
- From 24 May 2026 ILPs also issued at the Pithoragarh district hospital (room 10) right after the medical fitness test — https://www.devdiscourse.com/article/politics/3920017-new-permit-facility-opens-at-pithoragarh-district-hospital-for-adi-kailash-pilgrims
- Winter halt: ILPs stopped from 1 Dec 2025 as the lakes around Adi Kailash freeze — https://www.deccanchronicle.com/nation/uttarakhand-government-halts-adi-kailash-pilgrimage-for-winter-1920307 → planner months for Gunji = May–Nov.
- Monsoon 2026: ILPs suspended from 2 Jul (landslide risk); 2nd phase postponed to 20 Sep after the Kulagad Bailey bridge on Dharchula–Gunji washed away — https://theprint.in/india/ukahnd-second-phase-of-adi-kailash-yatra-in-pithoragarh-postponed-until-september-20/3042344/ → template best months May–Jun, Sep–Oct.
- Documents (general tourism page, undated): ID, passport photos, MBBS fitness certificate, police verification form, affidavit — https://www.euttaranchal.com/tourism/permits-for-adi-kailash-yatra.php
- Road: OSRM Dharchula–Gunji 80 km / 72 min is unrealistic for the border road → planner factor ×3.6 (≈ 4.3 h); Jageshwar/Dharchula legs ×1.6; any leg to Gunji is routed via Dharchula. Gunji altitude ~3,200 m, Jolingkong ~4,600 m (common figures; no official page found).

## Sikkim & Darjeeling (v3.9, 5 Dec 2026)
- Nathu La: open Wednesday–Sunday, Indian nationals only, permit through a registered Sikkim travel agent a day ahead (Sikkim Tourism, sikkimtourism.gov.in — protected areas / East Sikkim; also standard permit practice). Tsomgo (Changu) Lake: protected-area permit, photo ID + 2 photos; road closes after heavy snow.
- Foreign nationals: Restricted Area Permit (RAP) for Sikkim at Rangpo / Bagdogra (Sikkim Tourism, Ministry of Home Affairs RAP rules).
- Padmaja Naidu Himalayan Zoological Park & HMI, Darjeeling: closed on Thursdays (pnhzp.gov.in).
- Darjeeling Himalayan Railway joy ride: UNESCO World Heritage; tickets on IRCTC — price on request.
- Drive times: OSRM is ~3× too fast on NH10 / West Sikkim roads; typical Google/route times: Siliguri–Gangtok 114 km ≈ 4 h, Siliguri–Darjeeling 65 km ≈ 2½–3 h, Gangtok–Pelling 117 km ≈ 4½–5 h, Pelling–Darjeeling 66 km ≈ 3½ h → ROUGH factors gangtok 2.7, darjeeling 2.8, pelling 2.9.
- Best seasons: March–May and October–December (clear Kanchenjunga views Oct–Dec); monsoon Jun–Sep brings NH10 landslide closures. Hotel rates use the default hill peak windows (Mar 15–Jun 30, October, Dec 20–Jan 5), which match the Sikkim/Darjeeling high season.

## North Sikkim — Lachung, Yumthang, Zero Point (added 7 Dec 2026, v4.1)
- Protected area; tourist permits issued through registered tour operators at Gangtok; trips run on Sikkim tour taxis with route timings — India Today NE, 6 Sep 2025: https://www.indiatodayne.in/sikkim/story/travel-permits-to-sikkims-lachung-to-resume-from-september-8-tour-operators-directed-to-follow-route-timings-1273570-2025-09-06
- North Sikkim tourism closed about four months after the June 2025 landslides, resumed 8 Sep 2025 — All India Radio News, 7 Sep 2025: https://www.newsonair.gov.in/tourism-in-north-sikkim-to-resume-tomorrow-after-four-month-closure
- Drive time: OSRM Gangtok–Lachung 116 km / 121 min; operator norm 5–6 h → ROUGH factor 2.8 (≈ 5.5 h). Zero Point ≈ 23 km beyond Yumthang (same road) → paired with Yumthang on one day.

## 2026-12-08 — Kerala closures (v4.2)
- Mattancherry Palace museum (ASI), Kochi: closed Fridays → CLOSED_DAYS [5]; Paradesi Synagogue (Jew Town) closed Fridays & Saturdays (note).
- Tata Tea Museum (KDHP), Nallathanni, Munnar: closed Mondays → CLOSED_DAYS [1].
- Eravikulam National Park: closed every year about 1 Feb – 31 Mar for Nilgiri tahr calving (dates set yearly by Kerala Forest Dept) → sight months Apr–Jan.

## South Kerala (10 Dec 2026, v4.4)
- Napier Museum, Thiruvananthapuram: 'Timings (Monday Holiday)', 10:00 AM–4:45 PM, Wednesday 1:00–4:45 PM — https://www.keralatourism.org/destination/napier-museum-thiruvananthapuram/327/
- Sree Padmanabhaswamy Temple: only Hindus permitted inside; darshan slots 3:30 AM–12 noon and 4:30–7:20 PM (change on festivals) — https://www.keralatourism.org/destination/padmanabha-swamy-temple-thiruvananthapuram/13/ ; dress code men mundu/dhoti no shirt, women sari / set-mundu / skirt-and-blouse, dhotis on rent — https://www.keralatourism.org/faq/is-there-any-dress-code-for-padmanabha-swamy-temple

## Kanyakumari & Kumarakom (11 Dec 2026, v4.5)
- Padmanabhapuram Palace: "Visiting Hours: 9:00 - 12:30 hrs, 2:00 - 4:30 hrs (All days except Mondays)" — https://keralatourism.org/destination/padmanabhapuram-palace/244 ; "09.00 AM to 01.00 PM and 02.00 P.M to 04.30 P.M. Every Monday Holiday" — https://kanniyakumari.nic.in/tourist-place/padmanabapuram-palace/ → CLOSED_DAYS [1].
- Vivekananda Rock Memorial: "Timings: 8:00 a.m. to 4:00 p.m." — https://kanniyakumari.nic.in/tspot_vrm/ ; ferry (Poompuhar Shipping) extended to 7 am–5 pm in the May 2025 rush — https://www.dtnext.in/news/tamilnadu/boat-rides-in-kanniyakumariextended-by-two-hours-due-to-rise-in-tourist-footfall-834133 → note says "roughly 8 AM to 4 PM (longer in the busy season)".

## Tamil Nadu temple circuit (12 Dec 2026, v4.6)
- Ramanathaswamy Temple, Rameswaram: 5 AM–1 PM and 3 PM–9 PM; 22 theerthams inside — https://incredibleindia.gov.in/en/tamil-nadu/rameswaram/sri-ramanathaswamy-temple. 22-theertham bath ~5:30 AM–12:30 PM & 3–7 PM, small ticket; traditional dress expected — https://www.thomascook.in/blog/india-holidays/rameshwaram-temple-guide-timings-darshan/ (modified 30 Nov 2026).
- Dhanushkodi / Arichal Munai: Tamil Nadu Tourism https://www.tamilnadutourism.tn.gov.in/destinations/dhanuskodi-beach ; police stop tourists when the sea is rough (DT Next reports, e.g. https://www.dtnext.in/news/tamilnadu/tourists-visiting-dhanushkodi-temporarily-stopped-on-account-of-sudden-sea-rage-777398); e-pass directive Mar 2025 (not confirmed in force) https://www.dtnext.in/amp/story/news/tamilnadu/after-ooty-and-kodaikanal-e-pass-to-be-mandatory-for-entry-into-arichal-munai-in-dhanushkodi-825592
- Meenakshi Amman Temple: mobile phones banned inside since 3 Mar 2018 (Madras HC Madurai Bench) — https://www.deccanherald.com/archives/ban-mobile-phones-meenakshi-amman-1923003

## Kodaikanal (13 Dec 2026, v4.7)
- Pillar Rocks: "The entry timing to the Pillar rocks is between 9 am and 4 pm, including Sundays" (₹5 entry) — https://tamilnadutourism.tn.gov.in/destinations/pillar-rocks
- Guna Caves: "barricaded and grilled with iron bars … view the caves from a safe distance", Moir Point road 10 km — https://www.tamilnadutourism.tn.gov.in/destinations/guna-caves ; Pine Forest — https://tamilnadutourism.tn.gov.in/destinations/pine-forest-kodaikanal
- E-pass for vehicles registered outside the district, introduced May 2024, "extended indefinitely" (Oct 2024), epass.tnega.org — https://www.nativeplanet.com/news/e-pass-extended-for-kodaikanal-and-ooty-who-needs-it-who-s-exempt-how-to-get-one-013931.html ; checkpoints for all outstation vehicles + plastic bottle (< 5 L) ban, 14 Nov 2024 — https://www.dtnext.in/amp/story/news/tamilnadu/e-pass-mandatory-for-tourists-visiting-kodaikanal-vehicles-being-checked-at-7-spots-811166 (2024 sources — re-check next season).

## Ooty / Nilgiris + Coimbatore (14 Dec 2026, v4.8)
- Tamil Nadu e-pass still required in 2026 for outstation vehicles entering the Nilgiris and Kodaikanal (epass.tnega.org; Madras High Court order since May 2024; separate checks at the 5 Nilgiris border posts incl. Kalhatty road). Sources: https://ootymade.com/pages/how-to-apply-for-ooty-e-pass-online-latest-updates-news · https://www.nativeplanet.com/travel-guide/ooty-rose-show-2026-essential-travel-guide-e-pass-rules-and-traffic-diversion-updates-011-21031.html · https://www.dtnext.in/news/tamilnadu/coimbatore-separate-e-pass-mandatory-for-tourists-going-through-kalhatty-road · https://www.oneindia.com/chennai/ooty-e-pass-here-are-the-5-check-posts-in-nilgiris-how-to-book-passes-online-4134665.html
- Drive times: OSRM Coimbatore–Ooty 95 km / 104 min → shown ≈ 3 h (ROUGH ooty 1.65, Mettupalayam–Coonoor ghat); Ooty–Kodaikanal 256 km / 272 min → ≈ 7.5 h via Palani. Best months used for template tn-ooty-kodai: Sep–Oct, Dec–May (SW monsoon Jun–Aug in the Nilgiris, NE monsoon Nov in Kodaikanal).
- Sights: Botanical Garden (flower show in May), Ooty Lake boat house (TTDC), Doddabetta 2,637 m + tea factory, Rose Garden, Pykara falls & lake, Nilgiri Mountain Railway (UNESCO) Ooty–Coonoor — tickets on IRCTC, price on request, Coonoor Sim's Park / Lamb's Rock / Dolphin's Nose; Coimbatore Adiyogi (Isha) and Marudamalai.

## Karnataka — Bengaluru, Mysuru, Coorg (15 Dec 2026, v4.9)
- Mysuru Palace: daily 10:00 AM–5:30 PM, no photography inside the halls, lit up every Sunday and public holiday — https://www.nativeplanet.com/entry-details/mysore-palace-entry-fee-timings-2.html (third-party; re-check yearly).
- Brindavan Gardens: fountain show 6:30–7:30 PM Mon–Fri, 6:30–8:00 PM weekends/holidays; boating not operational — https://karnatakatourism.org/en/attractions/brindavan-gardens/ (updated 14 Dec 2026).
- Mysuru Zoo: "Every Tuesday Holiday", other days 8:30 AM–5:30 PM — https://mysuruzoo.info/visit → CLOSED_DAYS [2].
- Chamundeshwari Temple closes in the afternoon (2–3:30 PM) — https://www.thrillophilia.com/mysore-tourist-places
- Bandipur night ban, 8:30 PM–6 AM on the Gundlupet–Ooty road, in force Jan 2026 — https://www.onmanorama.com/news/kerala/2026/01/30/wayanad-bandipur-mega-tunnel-road.amp.html (Wikipedia says 9 PM; earlier time shown).
- Coorg: best Oct–Mar; Dubare 9–11 AM & 4:30–5:30 PM, best Oct–May — https://karnatakatourism.org/en/destinations/coorg/ ; boats suspended in heavy rain (28 May 2025) — https://starofmysore.com/tourists-banned-at-dubare-elephant-camp/ → sight months Oct–May. 2026 re-opening rules page could not be opened → elephant bathing is not promised.
- Drive times: OSRM Bengaluru–Mysuru 141 km/117 min, Mysuru–Coorg 119/90, Bengaluru–Coorg 254/202, Mysuru–Ooty 157/129 → ROUGH mysuru 1.5, coorg 1.8 (our estimate, not benchmarked against a live map).

## Madhya Pradesh — Ujjain, Omkareshwar, Maheshwar (16 Dec 2026, v5.0)
- Mahakal Bhasma Aarti: before dawn (4–6 AM), advance online pass + photo ID, dress code; phones not allowed in the inner temple — https://www.ujjaindarshan.com/bhasma-aarti-online-booking.html , https://www.ujjaindarshan.com/?p=2072 (third-party guides; the temple's own site was not opened → we show no hours, fee or booking window). Sanctum entry rule unknown → not mentioned.
- Omkareshwar: parikrama ~7 km — https://shriomkareshwar.org/Parikrama.aspx (official). Daily hours 5 AM–3:50 PM & 4:15–9:30 PM — https://blog.yatradham.org/omkareshwar-temple-timings/ (third-party, 2025) → we only say "short breaks". Statue of Oneness opening status unconfirmed → not listed as a sight.
- Maheshwar: sights https://www.mptourism.com/destination-maheshwar.php ; fort 9 AM–6 PM — https://india-guide.in/destinations/maheshwar/timings (single third-party source).
- Drive times: MP Tourism PDF (Indore Ujjain Omkareshwar Maheshwar Mandu, 5 nights): Indore–Ujjain 1.5 h, Ujjain–Omkareshwar 4 h, Omkareshwar–Maheshwar 1.5 h, Maheshwar–Mandu 1 h. OSRM 57/135/66/82 km → ROUGH 1.5–1.6.
- Not source-checked this run (general knowledge): Kal Bhairav, Mangalnath, Sandipani, Harsiddhi, Ram Ghat aarti, Khajrana, Rajwada/Sarafa notes; Rajwada closed day unknown → note says we confirm timings.

## Gujarat — Dwarka, Somnath, Gir (17 Dec 2026, v5.1)
- Gir jungle safari closed 16 June–15 October every year; Devalia Safari Park closed every Wednesday; original photo ID; registered gypsy — https://girlion.gujarat.gov.in/TermsConditions.aspx , https://girlion.gujarat.gov.in/AboutDevalia.aspx (official). Booking window conflict: terms say three months ahead, FAQ says 45 days — https://girlion.gujarat.gov.in/FAQ.aspx → we say "about three months".
- Dwarkadhish 6:30 AM–1 PM and 5–9:30 PM — https://www.incredibleindia.gov.in/en/gujarat/dwarka/dwarkadhish-temple , https://blog.yatradham.org/dwarka-temple-timings/ ; no phones/cameras, Nageshwar 15–18 km and closed in the afternoon, drive over the bridge to Beyt Dwarka — https://www.waytoindia.com/travel-guide/gujarat/dwarka (third-party).
- Sudarshan Setu open 24x7 — https://incredibleindia.gov.in/en/gujarat/dwarka/sudarshan-setu
- Somnath 6 AM–10 PM, aarti 7 AM / 12 noon / 7 PM, phones deposited, evening show except monsoon (start 7:45 or 8 PM, sources differ → no time shown) — https://www.thomascook.in/blog/india-holidays/somnath-temple-guide-timings-darshan/ , https://blog.yatradham.org/somnath-temple-darshan-timings/ (third-party; the trust's own site not opened).
- Drive: Somnath–Dwarka 233 km, 4–4.5 h — https://www.savaari.com/blog/somnath-to-dwarka/ . Ahmedabad and Rajkot legs = OSRM × our own factor (not benchmarked).
- Not source-checked (general knowledge): Ahmedabad and Rajkot sights and airport distances, Rukmini temple, Gomti Ghat, Shivrajpur, Triveni, Bhalka Tirth, Junagadh, rough sea at Somnath, dry-state note.

## Maharashtra — Nashik/Trimbakeshwar, Shirdi, Grishneshwar/Ellora (18 Dec 2026, v5.2)
- **Trimbakeshwar closed for public darshan 5 Dec 2026 – 31 Jan 2027** (58 days, Kumbh works; daily puja continues) — https://www.uniindia.com/west-india/religion-maha-trimbakeshwar-02by1/263749 (UNI, 2 Dec 2026), https://khanlist.com/story/trimbakeshwar-shiva-temple-will-be-closed-for-58-days-due-6db0c117 (collector's order, citing The Hindu). Reopening 1 Feb 2027 expected, not confirmed by the trust — https://nashikkumbhmela.org/trimbakeshwar-temple-closed-for-58-days-from-december-5-2026/ , https://tryambakeshwar.com/temple-status/ . The trust's own notice was not opened. Code: DATED_CLOSED in data/places.py. RE-CHECK late Jan 2027.
- Kumbh amrit snan 2 Aug, 31 Aug, 11 Sep (Nashik) / 12 Sep (Trimbakeshwar) 2027 — https://theprint.in/india/simhastha-kumbh-mela-to-begin-in-nashik-trimbakeshwar-on-oct-31-next-year/2643959 (PTI), https://www.deccanherald.com/india/maharashtra/cm-fadnavis-announces-schedule-of-simhastha-kumbh-mela-3567647 (June 2025 announcements).
- Shirdi aartis 5:15 AM / noon / sunset / 10 PM — https://sai.org.in/en/faq (official; opening hours differ between sources → not shown). Phones — https://blog.yatradham.org/?p=5202 , https://en.wikivoyage.org/wiki/Shirdi ; Shani Shingnapur 72 km (same).
- Grishneshwar shirt rule — https://www.incredibleindia.gov.in/en/maharashtra/chhatrapati-sambhaji-nagar/grishneshwar-temple . Ajanta closed Mondays — https://www.incredibleindia.gov.in/en/maharashtra/chhatrapati-sambhaji-nagar/ajanta-caves . Ellora closed Tuesdays — https://www.makemytrip.com/tripideas/attractions/ellora-caves , https://www.savaari.com/blog/ajanta-ellora-caves-travel-guide/ (third-party; the government page does not say).
- Drive times Mumbai–Aurangabad 7 h, Nashik–Aurangabad 3 h 45, Shirdi–Aurangabad 2 h 22 (Savaari, same page) → ROUGH 1.8 for all four.
- Bhimashankar left out: was shut for works Jan–Jun 2026, current status not checked.
- Not source-checked (general knowledge): Mumbai sights, Panchavati, Pandav Leni, vineyards, Bibi Ka Maqbara, Daulatabad, crowd days, season tips.

## Andhra Pradesh / Chennai side — Tirupati Balaji, Srikalahasti, Kanchipuram, Mahabalipuram (19 Dec 2026, v5.3)
- Vaikunta Dwara Darshan at Tirumala 20–29 Dec 2026; no ₹300 tickets on 20 and 21 Dec, darshan on those days by e-DIP tokens already allotted — https://tripunder.com/blog/vaikunta-ekadasi-2026-tirumala/ , https://yatratotemples.in/yatra-guides/vaikunta-ekadasi-tirupati/ (third-party; both cite the TTD notice of 27 Nov 2026; TTD's own site was not opened). How free darshan runs on 22–29 Dec: sources differ → not stated. Code: 'vaikunta' warning in planner.js (dead after 29 Dec 2026, can be removed).
- ₹300 ticket release: "about three months" (https://blog.wego.com/tirupati-darshan-guide/) vs "two months" (https://tirupatitirumalainfo.com/tirupati-darshan-complete-guide-2026-types-timings-costs-how-to-book/) → we say two to three months. Free darshan 3–8 h (same second page) → "many hours".
- Dress, cameras, alcohol/tobacco/meat — https://tripatini.com/profiles/blogs/top-15-tirupati-temple-rules-restrictions-2026-important (third-party). Phones: sources differ (allowed switched off / not allowed) → we advise leaving them in the car or cloakroom. Men in pant-shirt: sources differ → we only recommend dhoti or kurta-pyjama.
- Srikalahasti ~36 km from Tirupati, Rahu-Ketu puja 6 AM–6 PM, tokens at the counter — https://srikalahastitemple.org.in/?p=1060 , https://blog.yatradham.org/srikalahasti-temple-timings-chittoor/
- Mahabalipuram monuments 6 AM–6 PM, all days; Chennai 58 km ≈ 1½ h, Kanchipuram 67 km ≈ 1½–2 h, Tirupati 190 km ≈ 4 h — https://www.savaari.com/blog/?p=10007 , https://www.outlookindia.com/traveller/destinations/tamil-nadu-quick-guide-mahabalipuram/ . Chennai–Tirupati (~3 h) = OSRM × our factor, not benchmarked.
- Not source-checked (general knowledge): Kanchipuram temples and their afternoon closing, rough sea at Mahabalipuram, Chennai sights, Padmavathi / Kapila Theertham / Govindaraja notes, crowd days, best months.

## Odisha — Puri Jagannath, Konark, Bhubaneswar, Chilika (20 Dec 2026, v5.4)
- 2027 dates (almanac, not the temple): Snana Purnima Fri 18 Jun — https://www.prokerala.com/festivals/deva-snana-purnima.html ; Rath Yatra Mon 5 Jul — https://www.prokerala.com/festivals/puri-rath-yatra.html . Deities not seen for ~14 days after Snana Purnima — https://telanganatoday.com/anasar-ritual-begins-as-jagannath-temple-closes-after-snan-yatra (PTI, June 2026). Code: DATED_CLOSED 19 Jun – 16 Jul 2027; the END date (return from Gundicha, "about mid-July") is our estimate, no source read. Re-check with the temple in May 2027.
- Ratna Bhandar counting days: darshan only from the outer barricade (11, 14, 18 Dec 2026) — https://sambadenglish.com/latest-news/puri-jagannath-temple-ratna-bhandar-inventory-to-resume-from-december-11-counting-scheduled-for-three-days-12866300 ; 18 Dec postponed, new date awaited — https://ommcomnews.com/odisha-news/srimandir-ratna-bhandar-inventory-postponed-again-fresh-date-awaited/ . Shown as a tip; remove when the counting is over.
- Phones, gadgets, leather, umbrella not allowed — https://pbdindia.gov.in/religious-sites-advisory . Dress rule and Hindus-only tradition — https://hindutone.com/news/puri-jagannath-temple-latest-news-updates-2026/ (quotes Tribune 2024; official wording not found) ; outside viewing place — https://hurryupcabs.com/explore/spiritual-places-in-india/jagannath-temple-in-puri (cab company blog).
- Udayagiri/Khandagiri 9 AM–5 PM, Lingaraj afternoon break, Nandankanan closed Mondays — https://www.trawell.in/itineraries/bhubaneswar/4-day-trip/bhubaneswar-puri-konark-tour-in-4-days ; Monday also https://english.hindusthansamachar.in//Encyc/2025/10/1/New-Timings-Announced-for-Nandankanan.php . Konark hours: sources differ (6 AM–8 PM / 9 AM–5 PM) → not stated.
- Satapada ~50 km from Puri, boats by the local boat association — https://incredibleindia.gov.in/en/odisha/puri/satpada-dolphin-sanctuary
- Bhubaneswar–Puri ~60 km ≈ 1½ h — hurryupcabs page above + airport taxi times 1 h 28–1 h 35 on SlickTrip hotel listings. Konark legs = OSRM × 1.7, not benchmarked.
- Not source-checked (general knowledge): Hindus-only rule at Lingaraj, Mukteswara/Rajarani, Dhauli, Gundicha, Chandrabhaga, rough sea and lifeguards at Puri, Mahaprasad, best months.

## Pondicherry & Tiruvannamalai (v5.5, 21 Dec 2026)
- Matrimandir inner chamber: book at https://mmaccess.auroville.org.in/visitors/new (7 AM–12 PM, not Tuesdays; next 5 working days; closed to visitors Sundays & Tuesdays; children under 10 not permitted; closed in rain). Viewing point days not confirmed — re-check.
- Matrimandir hours 9 AM–6 PM, ~20 min from Puducherry: https://www.incredibleindia.gov.in/en/puducherry/puducherry/matrimandir
- Girivalam path 14 km; full moon + Karthigai + Tamil New Year crowds: https://tiruvannamalai.nic.in/girivalam/
- Arunachaleswarar 5:30 AM – 8:30 PM (page FAQ says 9:30 PM — conflicting): https://temple.yatradham.org/temple/arunachaleswarar-temple

## Chola temples — Trichy & Thanjavur (22 Dec 2026, v5.6)
- Saraswathi Mahal Library, Thanjavur: "Timings: 10.00 am to 1.00 pm and 1.30 pm to 5.30 pm." "Closed on Wednesdays and Govt.Holidays" — https://thanjavur.nic.in/tourist-place/saraswathi-mahal-library/ (same on https://www.incredibleindia.gov.in/en/tamil-nadu/thanjavur/saraswathi-mahal-library) → CLOSED_DAYS [3].
- Brihadeeswarar Temple: 06:00–12:30 and 16:00–20:30 — https://www.incredibleindia.gov.in/en/tamil-nadu/thanjavur/brihadeeswarar-temple (read partly as summary; re-check).
- Sri Ranganathaswamy, Srirangam: 06:00–07:15, 09:00–12:00, 13:15–18:00, 18:45–21:00 — https://www.incredibleindia.gov.in/en/tamil-nadu/tiruchirappalli/sri-ranganathaswamy-temple (summary; re-check).
- Rockfort Ucchi Pillayar: 6:30 AM–8 PM, ~400–437 steps, photography not allowed (booking site, secondary) — https://temple.yatradham.org/temple/rock-fort-temple. Not used for any rule.
- Gaps: Kumbakonam temple hours "noon to 4 PM" closure is general guidance, not source-checked per temple; Jambukeswarar timings not checked.

## Chidambaram & Vellore (23 Dec 2026, v5.7)
- Thillai Nataraja, Chidambaram: "6 AM to 12:30 PM and 4:30 PM to 10 PM" and "6:00AM to 12:00Noon and 5:00PM to 10:00PM" on the same page — https://www.tnurbantree.tn.gov.in/chidambaram/places-of-interest/ ; trawell 6 AM–12 PM & 5–10 PM daily, dress code (dhoti/trousers, saree/salwar; no shorts/sleeveless) — https://www.trawell.in/tamilnadu/chidambaram/nataraja-temple . Planner text: "about 6 AM to 12 noon and 5 PM to 10 PM".
- Sripuram Golden Temple, Vellore: 8 AM–8 PM daily, star path ~1.8 km, ~6–10 km from Vellore — https://www.trawell.in/tamilnadu/vellore/sripuram ; "Electronic devices and mobile phones are not allowed inside the temple" (also says 4 AM–7 PM elsewhere on the page) — https://www.makemytrip.com/tripideas/attractions/sri-lakshmi-narayani-golden-temple . Not checked against the temple's own site.

## v5.8 — Hampi & Badami (24 Dec 2026)
- Hampi monuments: "In general Hampi is open to visit and explore from sunrise to sunset. Except the museums, the rest of the attractions are open on all days of the week." Vittala Temple, Zenana Enclosure/Lotus Mahal, Queen's Bath 6 am–6 pm; "Archeology Museum @ Kamalapura, 10am to 5pm Closed on Friday" — https://hampi.in/hampi-monument-timings (third-party, retrieved 24 Dec 2026). incredibleindia.gov.in/en/karnataka/hampi/archaeological-museum gives 10 AM–5 PM (no closed day shown).
- Badami cave temples 9:00 AM–5:30 PM — https://incredibleindia.gov.in/en/karnataka/badami/cave-temples
- Pattadakal 8:00 AM–6:00 PM — https://www.incredibleindia.gov.in/en/karnataka/badami/pattadakal
- Aihole 6:00 AM–6:00 PM — https://www.incredibleindia.gov.in/en/karnataka/badami/aihole
- Badami Archaeological Museum 9 AM–5 PM, "(Friday closed)" — https://www.incredibleindia.gov.in/en/karnataka/badami/archaeological-museum (read from page summary; confirm next season)
- Not source-checked: Anjanadri 575 steps, Matanga Hill climb time, Hampi village no-alcohol rule (common guide wording).
- Drive times (OSRM × ROUGH): Bengaluru–Hampi 338 km ≈ 5½–6 h, Hampi–Badami 142 km ≈ 3 h, Badami–Bengaluru 450 km ≈ 8–8½ h.

## Statue of Unity, Ekta Nagar (25 Dec 2026)
- Closed Mondays; open about 8 AM–6 PM; viewing gallery ≈153 m — https://www.incredibleindia.gov.in/en/gujarat/vadodara/statue-of-unity (page summary) and https://theunitytourism.com/blog/is-the-statue-of-unity-closed-on-monday-everything-visitors-need-to-know (private ticket site, 27 May 2026; projection-mapping show 7:15 PM, Narmada Maha Aarti 8 PM).
- Its header says 7 AM–10 PM Mon–Sun, contradicting its own body — not used.

## Vadodara & Pavagadh (v6.0, 26 Dec 2026)
- Laxmi Vilas Palace, Vadodara: "10:00 AM - 05:00 PM (Mondays closed)" — https://www.incredibleindia.gov.in/en/gujarat/vadodara/laxmi-vilas-palace → CLOSED_DAYS [1].
- Mahakali (Kalika) Mata Temple, Pavagadh: opening 05:00 AM, closing 07:00 PM (page also says "dawn till late at night") — https://www.incredibleindia.gov.in/en/gujarat/vadodara/mahakali-temple ; darshan 5 AM–7 PM, aarti 5 AM / 6:30 PM, ~2,000 steps on foot, ~250 steps after the ropeway, Vadodara 54 km — https://blog.yatradham.org/pavagadh-temple-timings/ (third-party).
- Pavagadh ropeway: Manchi (Machi) Haveli ground station, 774 m, 6 minutes, 6:00 am–6:45 pm, ₹150 (2025) — https://en.wikipedia.org/wiki/Pavagadh_ropeway (yatradham says 6 AM–6 PM, last return 7:30 PM: sources disagree, note says "about").
- Champaner-Pavagadh Archaeological Park: sunrise to sunset; Jama Masjid, Sahar ki Masjid, Kevada Masjid — https://www.incredibleindia.gov.in/en/gujarat/champaner/champaner-pavagarh-archaeological-park
- Navratri crowd note now covers Pavagadh (MATA list). Hotel classes: Vadodara = metro (₹3,500), Pavagadh = pilgrim (₹3,480) — not benchmarked this run.

## Ambaji & Modhera (27 Dec 2026, v6.1)
- Ambaji darshan timings (from 16 Jul 2026): aarti 7–8 AM, darshan 8–11:30 AM, 12:30–4:30 PM, evening aarti 7–7:30 PM, darshan 7:30–9 PM — https://deshgujarat.com/2026/07/14/ambaji-temple-revises-aarti-darshan-timings-from-july-16/ (ambajitemple.in homepage shows 4:15 PM — "about" used).
- Gabbar ropeway temporarily suspended from 1 Jan 2027 for the Shakti Corridor project; new ~1 km, 8-seat system, no date — https://deshgujarat.com/2026/12/02/365109/ ; https://en.wikipedia.org/wiki/Ambaji_ropeway
- Gabbar "999+ steps" — https://ambajitemple.in/ (light & sound show on hold).
- Modhera Sun Temple + Surya Kund 7 AM–6 PM daily; Rani ki Vav 8 AM–6 PM daily, no weekly closure stated — https://india-guide.in/destinations/modhera/timings , https://india-guide.in/destinations/patan/timings (third-party; incredibleindia pages give no hours). Rani ki Vav ~64 m long, UNESCO 2014 — Gujarat Tourism one-day Patan–Modhera PDF.
- Bhadarvi Poonam fair date not published on ambajitemple.in (registration page only) → tip only, no dated note.

## Pune + Bhimashankar Jyotirlinga (28 Dec 2026, v6.2)
- Temple closed for public darshan from 9 Jan 2026 (Kumbh 2027 infrastructure works); reopened for devotees from **15 June 2026** (acting District Collector Gajanan Patil; FPJ updated 31 May 2026 — URL slug says "june-10", headline/body say June 15) — https://www.freepressjournal.in/pune/pune-darshan-to-resume-at-bhimashankar-temple-from-june-10-after-nearly-five-month-closure . Hall works "continue in phases without affecting temple visits".
- Online registration mandatory, from 5 Jun 2026, cap ~1,000 devotees/day; timing 7 AM–11 PM — only in https://curlytales.com/india/trending/closed-for-over-months-when-will-bhimashankar-temple-reopen-how-to-register-for-darshan/ (rewrite, not in FPJ) → planner note says "registration with a daily limit was announced, register before the trip"; timings NOT shown. **Re-check status monthly** (no later closure found 28 Dec 2026).
- Drive: Pune–Bhimashankar 110 km (OSRM 101 min) → ROUGH 1.8 ≈ 3 h; Bhimashankar–Nashik 208 km ≈ 5 h, so a 1-night Nashik stop after it pushed Trimbakeshwar to "Also possible" → trail template keeps Nashik 2 nights.

## Gokarna — Mahabaleshwar temple (29 Dec 2026, v6.3)
- Timings 6 AM–12:30 PM, closed 12:30–5 PM, 5–8 PM, all days; "can shift on festival days, ekadashi, Pradosham and Mondays" — https://karnatakatourism.org/attractions/mahabaleshwar-temple-gokarna (reviewed 14 Dec 2026); same hours https://karnatakatourism.org/destinations/gokarna and blog.yatradham.org.
- Dress: men dhoti/pancha bare-chested, women sari/salwar, jeans & shorts prohibited, "strictly enforced" (destinations page); attraction page softer ("shirt may be removed"). Note says "usually bare-chested in the inner sanctum".
- Non-Hindus: "restricted from the inner sanctum" (destinations page) vs "discretion of the priests" (attraction page) → note: "may be kept out of the inner sanctum". Photography prohibited inside.
- Beaches: main beach strong currents; Om bay calmer; Half Moon/Paradise only by cliff trek (2–4 h) or boat; Jun–Sep beaches closed for swimming. Best Oct–Feb. Murudeshwar 80 km, Yana 52 km, Hubli 140 km, Goa ~145 km (~3 h).
- Drive: OSRM Hubballi–Gokarna 146 km 114 min → ROUGH gokarna 1.6 ≈ 3 h; Badami–Gokarna 251 km ≈ 5 h; Goa (Calangute)–Gokarna 154 km ≈ 4 h.

## Chikmagalur — Mullayanagiri / Baba Budangiri, Belur & Halebidu (30 Dec 2026, v6.4)
- Mullayanagiri–Baba Budangiri hill road: online car booking on the district website chikkamagaluru.nic.in/en/tourism from 1 Sep 2025; two slots 6 AM–12 noon and 1–6 PM; fees ₹50 bike / ₹100 car / ₹150 motor vehicle / ₹200 Tempo Traveller (Deccan Herald, 30 Aug 2025: https://www.deccanherald.com/india/karnataka/online-booking-for-mullayyanagiri-bababudangiri-from-sept-1-3703974). Plan: 600 vehicles per slot, suspended on red alert / temple fairs (PTI via ThePrint, 16 Jul 2025: https://theprint.in/india/karnataka-authorities-to-regulate-vehicle-flow-to-mullayanagiri-hill-station-to-prevent-landslides/2692581). June 2026: online system 'limits entry to 1,200 vehicles per day' (Deccan Herald 29 Jun 2026: https://www.deccanherald.com/india/karnataka/tourists-flock-to-soak-in-cozy-weather-at-chikkamagaluru-4055398). Note shows the booking + slots only, no fee or cap (not confirmed for 2026 on the official page). **Re-check the district page monthly.**
- Belur Chennakeshava: open daily 7:30 AM–7:30 PM (karnatakatourism.org/en/attractions/chennakeshava-temple, reviewed 14 Dec 2026). Halebidu timings not checked → note gives none.
- Drive: OSRM Bengaluru–Chikmagalur 236 km 188 min → ROUGH chikmagalur 1.3 ≈ 4 h; Coorg 147 km, Mysuru 188 km. Geo legs > 400 km dropped (Goa 452 km).

## Murudeshwar & Kollur Mookambika (v6.5, 31 Dec 2026)
- Murudeshwara temple: darshan 6:00 AM–1:00 PM and 3:00–8:30 PM, entry free; Shiva statue "123-foot"; Raja Gopuram "20 storeys (249 feet)" with a lift (₹10–20 approx.); Netrani Island a short boat ride, scuba/snorkelling; best Oct–Feb/Mar — https://karnatakatourism.org/tour-item/murudeshwara/ (page gives Gokarna both 30 km and 78 km; OSRM 77 km used).
- Dress code (inner sanctum / sacred areas): men dhoti (panche) or full formal trousers, women sari or salwar kameez — Deccan Herald / PTI 23 Jun 2025 https://www.deccanherald.com/india/karnataka/murudeshwar-temple-in-karnataka-enforces-dress-code-3598862
- Kollur Sri Mookambika: open 5:00 AM–9:00 PM daily, darshan paused briefly for rituals; men dhoti or formal pants, women sari/traditional; no shoes inside; Mangaluru 130 km — https://karnatakatourism.org/en/attractions/sri-mookambika-temple (reviewed 14 Dec 2026). Midday closures 11:30–12:00 and 12:20–12:45 per https://www.zingbus.com/blog/kollur-mookambika-temple-timings/ (third-party) → note says "short breaks for pujas around midday". Murudeshwar → Kollur ~65 km is an estimate (not OSRM-checked).

## Udupi Sri Krishna Matha & Mangaluru hub (v6.6, 1 Jan 2027)
- Darshan: karnatakatourism.org "Udupi Sri Krishna temple" page — "4:30 AM – 9:30 PM daily (rituals pause the queue at intervals)"; dress modest, men may need to remove shirts for the inner sanctum, women full-length clothing; footwear outside; photography restricted in the main shrine; Kanakana Kindi nine-holed silver window; free Anna Prasada daily. https://karnatakatourism.org/tour-item/udupi-sri-krishna-temple/
- Conflicting hours: incredibleindia.gov.in summary "05:30 AM to 11:00 AM and 06:00 PM to 09:00 PM" (page summary only); karnatakatourism.org Udupi itinerary "5:00 AM – 9:00 PM" (https://www.karnatakatourism.org/tour-item/udupi/, last updated 14 Dec 2026). Planner text says "about 5 AM to about 9 PM, queue stops for pujas" — no exact slot promised. TODO: confirm with the Matha.
- Udupi page (same URL): best Oct–Feb/Mar; Malpe ~6 km, St Mary's Island (hexagonal basalt, GSI National Geological Monument) by boat from Malpe; Kapu lighthouse (1901) 16 km from Udupi station; Hasta Shilpa Heritage Village Manipal 5 km. St Mary's boat season not on the page → note says "stop in the monsoon, roughly June to September" (general monsoon fishing-ban/sea closure; not verified per operator).
- Kollur from Udupi ~75 km (approximate, not OSRM-checked).
- Roads (OSRM via patch_roads.py): Mangaluru–Udupi 55 km / 49 min, Udupi–Murudeshwar 102 km / 83 min, Mangaluru–Murudeshwar 156 km / 129 min, Udupi–Gokarna 175 km; ROUGH 1.5 on both (NH66 town traffic).

## Dharmasthala & Kukke Subramanya (v6.7, 2 Jan 2027)
- Dharmasthala: karnatakatourism.org/en/destinations/dharmasthala (last reviewed 14 Dec 2026) — 75 km from Mangaluru, Kukke 55 km; free meals to all pilgrims; 39-ft Bahubali statue; Manjusha + vintage car museum; "Dress modestly". No darshan hours on the official page. Udayavani 28 Oct 2021 (Deepavali change, old): shrine 6 AM–2:30 PM, 5–8:30 PM; Manjusha 9–5; car museum 8:30–1, 2–7 → planner says only "early morning to about 8:30 PM with a break in the afternoon".
- Kukke: karnatakatourism.org/en/attractions/kukke-subramanya-temple (updated 22 Oct 2026) — airport 105 km, Bisle ghat 20 km, Subramanya Road station 12 km, "Dress modestly". Third-party guide kukkedevasthanam.org.in/temple-timings (15 Oct 2026, says not official): 5 AM–9 PM closed 1:30–3:30 PM (visitor box says 6–1:30 & 3:30–8:30); Ashlesha Bali shifts 6:30 / 8:30 AM / 5 PM; Sarpa Samskara 2 days, booking on itms.kar.nic.in; men remove shirt/banian; women no sleeveless/shorts. No fixed hours shown in the planner; no paid darshan tiers shown (unverified).
- Roads (OSRM patch_roads.py): Mangaluru–Dharmasthala 75 km / 64 min, Dharmasthala–Kukke 53 km / 50 min, Kukke–Mangaluru 106 km / 89 min, Kukke–Udupi 157 km; ROUGH 1.7 / 1.8 (ghat roads).
