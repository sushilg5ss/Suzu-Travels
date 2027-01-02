# Rate sources (v0.1, 15 Oct 2026)

| Item | Value used | Basis | Checked |
|---|---|---|---|
| Car ₹/km (sedan 12, Ertiga 14, Crysta 19, Tempo 26, Urbania 36), driver ₹400/₹500 per night | same as live /cabs/ engine | `cab-kit/cabs_data.py` (branch `cabs`), benchmarked weekly by the Cab SEO, Fares & QA agent (`research/fare-watch.csv`) | 15 Oct 2026 |
| Min 250 km/day billing (150 on Kashmir/Ladakh union days) | engine | Standard North-India outstation billing; union days use local-taxi pricing instead | 15 Oct 2026 |
| Hotel Manali mid-range | 3,400 MAP/room-night (popular hill class) | championtraveler.com "cost of a trip to Manali": 2–3★ room $33–48/night; 4–5★ $82–129/night (no date on page) → MAP + higher-side buffer | 15 Oct 2026 |
| Luxury tier ×2.6 | ≈ ₹8,800/night in popular hills | same source, 4–5★ range | 15 Oct 2026 |
| Peak ×1.25 and windows | Suzu's own homepage rule (15 Mar–30 Jun, all Oct, 20 Dec–5 Jan) | Homepage agent brief | 15 Oct 2026 |
| Service 10 % + GST 5 % | tour-operator GST 5 % (no ITC) | — | 15 Oct 2026 |

TODO (BACKLOG #2): replace the single generic source with 3-date public listing samples per class (MakeMyTrip / Agoda / Booking.com) for Shimla, Manali, Dharamshala, Dalhousie, Kasol, Kaza, Sangla, Katra, Haridwar, Srinagar, Gulmarg, Leh.

---
# Rate audit #1 — 16 Oct 2026 (BACKLOG #2, partial)

Source: live hotel metasearch (SlickTrip / Google Hotels data, via MCP), 2 adults, 1 room, 1 night, filter ≥3★, sorted cheapest first, prices "cheapest room" USD, converted at ₹88/$. Off-peak dates: 18 Nov 2026 and 10 Feb 2027 (Leh: 10 Jun 2027, peak).
Method: "public deluxe MAP" = median of the first ~6 priced 3★/4★ listings with guest rating ≥ 4.0, × 1.12 (room GST, prices may be pre-tax) + ₹900/room dinner for 2 (MAP). Target base rate = 0.87 × public (so base + 10 % service + 5 % GST ≈ public retail → estimate never below what a guest sees online). Max +15 % per class per run unless a place is reclassified.

| Place | Date | Priced listings (USD/night, ≥4.0) | Median | Public deluxe MAP ₹ | Planner deluxe before → after |
|---|---|---|---|---|---|
| Manali | 18 Nov 26 | 26, 28, 29, 35, 45, 48 | 32 | 4,050 | 3,400 → 3,800 (hill_premium) |
| Manali | 10 Feb 27 | 21, 26, 34, 35, 40, 42 | 34.5 | 4,300 | ″ |
| Shimla | 18 Nov 26 | 37, 39, 41, 45, 46 (3.9★ 26 excluded) | 41 | 4,940 | ″ |
| Shimla | 10 Feb 27 | 45, 49, 65 | 49 | 5,730 | ″ |
| Dharamshala | 18 Nov 26 | 18, 27, 31, 37, 46, 49 | 34 | 4,250 | ″ |
| Kasol | 18 Nov 26 | 22, 33, 33, 45 | 33 | 4,150 | 2,800 → 3,200 (hill, +14 % cap; one sample only) |
| Katra | 18 Nov 26 | 19, 31, 33, 35, 37, 41 | 34 | 4,250 | 2,400 → 4,000 (new class pilgrim_city) |
| Katra | 10 Feb 27 | 14, 29, 42, 47, 47, 48 | 44.5 | 5,290 | ″ |
| Haridwar | 18 Nov 26 | 26, 29, 33, 46, 47, 58 | 39.5 | 4,790 | ″ |
| Srinagar | 18 Nov 26 | 46, 65, 86 (no 3★ listed) | 65 | 7,330 (4★) | 3,800 → 4,400 (kashmir; super-deluxe 4★ now 6,380) |
| Srinagar | 10 Feb 27 | 73, 108, 137 (4★) | 108 | 11,540 (4★) | ″ |
| Leh | 10 Jun 27 (peak) | 20, 30, 31, 83 | 30.5 | 3,910 | 3,900 ×1.25 peak = 4,875 → unchanged (above market) |
| Manali luxury | 18 Nov 26 | 5★ 48, 116, 142 | 116 | 12,330 | 9,880 (×2.6) ≈ 0.8× → unchanged, re-check next audit |

Not sampled yet (unchanged): metro, remote, small pilgrim towns (Naina Devi, Chintpurni, Jwala Ji, Kangra, Chamunda, Char Dham towns), Gulmarg/Pahalgam, Nubra/Pangong. Next audit: these + MakeMyTrip package listings for the 3 top templates.
Search URLs (re-open to re-check): https://slicktrip.com/hotels?key=Manali,-Himachal-Pradesh,-India%3B2026-11-18%3B2026-11-19%3B2%3B0&hotel_class=3,4,5 (swap place/dates).

---
# Rate audit #2 — 18 Oct 2026 (BACKLOG #2, classes not sampled in #1)

Same source and method as audit #1 (live hotel metasearch via MCP, 2 adults · 1 room · 1 night, ≥3★, cheapest first, USD × ₹88; public deluxe MAP = median of first ~6 priced listings with rating ≥ 4.0 × 1.12 + ₹900; target base ≈ 0.87 × public; max +15 % per class per run unless a place is reclassified). Off-peak date 18 Nov 2026; remote/Ladakh on 10 Jun 2027 (peak ×1.25 compared).

| Place (class) | Date | Priced listings (USD) | Median | Public deluxe MAP ₹ | Planner deluxe before → after |
|---|---|---|---|---|---|
| Gulmarg (kashmir) | 18 Nov 26 | 49, 66, 80, 112, 201 (3.8★ 118 excl.) | 80 | 8,790 | 4,400 → **6,800 new class `kashmir_resort`** (Gulmarg, Pahalgam, Sonamarg) |
| Pahalgam (kashmir) | 18 Nov 26 | 33, 58, 75, 80, 92, 116 | 77.5 | 8,540 | ″ |
| Srinagar (kashmir) | audit #1 | — | — | 7,330 (4★) | 4,400 → 5,000 (+14 %, cap; still below — re-check) |
| Jaipur (rajasthan) | 18 Nov 26 | 28, 31, 61, 89, 110 (3–4★) | 61 | 6,910 | 3,600 → 4,100 (+14 %, cap) |
| Udaipur (rajasthan) | 18 Nov 26 | 28, 30, 33, 37, 45, 55 | 35 | 4,350 | ″ |
| New Delhi (metro) | 18 Nov 26 | 34, 106, 124, 133, 139, 170 (bimodal; cheapest 4★ 4.4 = 34) | — | 4,250 (cheapest good 4★) | 3,200 → 3,500 (+9 %) |
| Amritsar (metro) | 18 Nov 26 | 11, 18, 22, 28, 31, 33 | 25 | 3,360 | ″ (now above market, OK) |
| Kangra / Dharamshala side (pilgrim) | 18 Nov 26 | 32, 38, 52, 53, 71, 76 | 52.5 | 6,080 (3–5★ mix) | 2,400 → 2,750 (+15 %, cap; small temple towns have fewer listed 3★) |
| Kaza (remote) | 10 Jun 27 | 26, 29, 32, 40, 50, 59 | 36 | 4,450 | 3,600 × 1.25 peak = 4,500 → unchanged (above) |
| Nubra (ladakh) | 10 Jun 27 | 44, 49, 55, 56 (+ 5★ 206, 253) | 55.5 | 6,370 | 3,900 → 4,300 (+10 %; Leh was above market in #1) |

Note: Rajasthan's real high season is Oct–Mar (our peak windows are hill-based); flagged for a Rajasthan-specific peak window in a later run.
Next audit: Srinagar + Jaipur again (both still below target after the cap), small Mata towns (Chintpurni, Jwala Ji, Naina Devi), Char Dham towns, Manali luxury.

# Rajasthan high-season window — 23 Nov 2026 (v2.8)
Rajasthan city/heritage hotels peak in the cool months Oct–Mar (Diwali, Pushkar fair, Christmas–New Year, wedding season) and are off-season Apr–Sep (heat, monsoon). Audit #2 already showed Jaipur's public deluxe MAP at ₹6,910 on 18 Nov vs our ₹4,100 base. Change: `rates.json` hotel.peak.by_class.rajasthan = 1 Oct – 31 Mar (×1.25), replacing the hill windows for that class only (Mount Abu = hill class, Pushkar = pilgrim class keep the default windows). Effect: Rajasthan Royal 2 adults deluxe 10 Dec ₹46,000/adult (8 peak nights); 10 May ₹41,700/adult.
Sources (season, neutral/industry): https://www.thomascook.in/india-tourism/best-time-to-visit-rajasthan · https://www.sotc.in/tourism/rajasthan-tourism/best-time-to-visit-rajasthan · https://www.skyscanner.co.in/news/best-time-to-visit-rajasthan

# Gulmarg snow & ski season — 24 Nov 2026 (v2.9)
Gulmarg (class kashmir_resort, deluxe ₹6,800 off-peak) had no winter peak: our default windows give it only 20 Dec–5 Jan, but Dec–early Mar is Gulmarg's costliest season (gondola/ski). Public data: zoutons Gulmarg guide (27 Aug 2026) — "Winter (Dec–early Mar): Peak of peaks", "January-February weekends are the most expensive nights of the Gulmarg year", mid-range near gondola ₹4,000–10,000/night; travelcoffee (28 Oct 2026) — sampled rates for 15 Dec 2026, 2 adults: median ₹6,207 (1–2.5 km from Gondola), ₹11,231 (within 1 km), ₹2,741 (Tangmarg). Room-only figures; our MAP deluxe ₹6,800 → ₹8,500 with peak keeps us at/above the mid band.
Change: `rates.json` hotel.peak.add_by_place.gulmarg = 15 Dec – 14 Mar (×1.25) added on top of the default windows (15 Mar–30 Jun, Oct, Christmas–New Year already peak). Pahalgam / Sonamarg winter stays off-peak (no evidence of a winter high season).
Sources: https://zoutons.com/news/gulmarg-trip-guide-2026 · https://travelcoffee.in/blog/gulmarg-vs-tangmarg-stay-in-winter

# Rate audit #3 — 25 Nov 2026 (v3.0) — small Mata towns + Char Dham towns
Same method as audits #1/#2 (live hotel metasearch via MCP, 2 adults · 1 room · 1 night, cheapest first, USD × ₹88; public deluxe MAP = median priced listing × 1.12 + ₹900; target base ≈ 0.87 × public; max +15 % per class per run).

| Place (class) | Date | Priced listings (USD) | Median | Public deluxe MAP ₹ | Planner deluxe before → after |
|---|---|---|---|---|---|
| Chintpurni (pilgrim) | 15 Jan 27 | 17, 21, 24, 44 (4★), 46, 116 (4★) | 34 | 4,250 | 2,750 → **3,160** (+15 %, cap) |
| Uttarkashi (pilgrim) | 15 Sep 27 | 14, 15, 27, 31, 31, 115 (6 of 12 unpriced) | 29 | 3,760 | ″ |
| Badrinath (pilgrim) | 15 Sep 27 | 3★ Hotel Dwarikesh 74 only (7 of 8 ≥3★ unpriced — 2027 yatra rates not out) | — | ~8,190 (1 listing) | ″ — thin; re-check Apr 2027 when yatra rates publish |
| Guptkashi (pilgrim) | 15 Sep 27 | 0 of 12 priced | — | — | re-check Apr 2027 |

Kangra (audit #2) was 6,080 public. The pilgrim class is still below target after the cap → re-check next audit (with Jwala Ji, Naina Devi). Char Dham towns: flag for a yatra-season (May–Jun, Sep–Oct) by_class window once 2027 rates are published.
Source: https://slicktrip.com/hotels (searches above, run 25 Nov 2026).

# Rate audit #4 — 26 Nov 2026 (v3.1) — Srinagar, Jaipur, Jwala Ji, Naina Devi
Same method (live hotel metasearch via MCP, 2 adults · 1 room · 1 night, cheapest first, USD × ₹88; public deluxe MAP = median priced listing × 1.12 + ₹900; target base ≈ 0.87 × public; max +15 % per class per run). Srinagar/Jaipur: ≥3★ filter, deluxe-comparable median = 3–4★ listings (5★ excluded) except Jaipur July (cheap 5★ included, few 3–4★ priced).

| Place (class) | Date | Priced listings (USD) | Median | Public deluxe MAP ₹ | Planner deluxe before → after |
|---|---|---|---|---|---|
| Srinagar (kashmir) | 15 Jan 27 (off-peak) | 3–4★: 62, 65, 97, 104, 110, 172 (5★ 127–311) | 100 | 10,800 | 5,000 → **5,750** (+15 %, cap; still far below → next audit) |
| Jaipur (rajasthan) | 15 Jan 27 (peak) | 3–4★: 50, 68, 71, 86, 100 | 71 | 7,900 (vs our peak 4,100 × 1.25 = 5,125) | 4,100 → **4,700** (+15 %, cap) |
| Jaipur (rajasthan) | 15 Jul 27 (off-peak) | 50 (5★ deal), 57, 62, 75, 120 | 62 | 7,010 | ″ — target ≈ 6,100, still below → next audit |
| Jawalamukhi / Jwala Ji (pilgrim) | 15 Jan 27 | 23, 27, 50, 55, 56, 116, 124 (5 unpriced) | 55 | 6,320 | 3,160 → **3,480** (= target 0.87 × median of Chintpurni 4,250 / Uttarkashi 3,760 / Naina Devi 3,660 / Jwala Ji 6,320 ≈ 4,000) |
| Naina Devi (pilgrim) | 15 Jan 27 | 15, 25, 25, 31, 45, 55 (6 unpriced; some Anandpur Sahib) | 28 | 3,660 | ″ |

Pilgrim class now at target. Kashmir (Srinagar) and Rajasthan still below → continue +15 %/run in later audits. Char Dham yatra-season window: re-check Apr 2027.
Source: https://slicktrip.com/hotels (searches above, run 26 Nov 2026).

# Rate audit #5 — 27 Nov 2026 (v3.2) — Srinagar/Jaipur step + Udaipur, Jodhpur spot-check
Same method (live hotel metasearch via MCP, 2 adults · 1 room · 1 night, ≥3★, cheapest first, USD × ₹88; public deluxe MAP = median 3–4★ priced listing × 1.12 + ₹900; target base ≈ 0.87 × public; max +15 % per class per run).

| Place (class) | Date | Priced 3–4★ listings (USD) | Median | Public deluxe MAP ₹ | Planner deluxe before → after |
|---|---|---|---|---|---|
| Udaipur (rajasthan) | 15 Jan 27 (peak) | 12, 31, 37, 42, 43, 44, 65, 128 (5★ 190–672) | 42.5 | 5,090 | ″ |
| Jodhpur (rajasthan) | 15 Jan 27 (peak) | 50, 79, 106, 110, 113 (5★ 116–1,249) | 106 | 11,350 | ″ |
| Rajasthan class (Jaipur 7,900 / 7,010 · Udaipur 5,090 · Jodhpur 11,350) | — | — | — | median ≈ 7,450 → target ≈ 6,500 | 4,700 → **5,400** (+15 %, cap; still below → next audit) |
| Srinagar (kashmir) | audit #4 (15 Jan 27) | — | 100 | 10,800 → target ≈ 9,400 | 5,750 → **6,600** (+15 %, cap; still below → next audit) |

Effect (2 adults deluxe): Rajasthan Royal 10 Dec ₹49,900 → ₹54,000/adult, 10 May ₹45,000 → ₹48,200; Kashmir (gmpeak) 15 Jan ₹29,000 → ₹29,900; Shimla–Manali unchanged (₹23,300 rjpeak.sm).
Source: https://slicktrip.com/hotels (searches above, run 27 Nov 2026).

# Rate audit #6 — 28 Nov 2026 (v3.3) — Srinagar/Rajasthan step (no new searches)
Same targets as audits #4–#5 (Srinagar public ≈ ₹10,800 → target ≈ 9,400; Rajasthan class median ≈ ₹7,450 → target ≈ 6,500); max +15 % per class per run.

| Class | Before → after | Status |
|---|---|---|
| kashmir (Srinagar) | 6,600 → **7,550** (+14.4 %) | still below target → one more step (~8,650), then re-measure |
| rajasthan | 5,400 → **6,200** (+14.8 %) | within 5 % of target → stop; re-measure next season |

Effect (2 adults deluxe): Rajasthan Royal 10 Dec ₹54,000 → ₹58,600/adult, 10 May ₹48,200 → ₹51,900; Kashmir (gmpeak) 15 Jan ₹29,900 → ₹31,000, 15 Nov ₹30,100; Shimla–Manali unchanged (₹23,300 rjpeak.sm).

# Rate audit #7 — 29 Nov 2026 (v3.4) — Srinagar final step (no new searches)
| Class | Before → after | Status |
|---|---|---|
| kashmir (Srinagar) | 7,550 → **8,650** (+14.6 %) | within ~8 % of target 9,400 → stop; re-measure with live searches |

Effect (2 adults deluxe): Kashmir (gmpeak) 15 Jan ₹31,000 → ₹32,300/adult, 15 Nov ₹30,100 → ₹31,300; Rajasthan/Shimla–Manali unchanged.

# Rate audit #8 — 30 Nov 2026 — Srinagar re-measure with live searches (no rate change)
Public metasearch, 1 night, 2 adults, 3★+ (cheapest room, mostly with breakfast), searched 30 Nov 2026.

| Place | Date | 3–4★ prices ₹/night | Median | Our deluxe (MAP) | Verdict |
|---|---|---|---|---|---|
| Srinagar | 15 Jan 27 (our off-peak) | 2,318 (3★), 6,860, 6,860, 7,787, 11,588, 15,853 (5★ 11,774–28,831) | 7,324 (≈ 8,400 with MAP) | 8,650 | at / above market → keep |
| Srinagar | 15 May 27 (our peak ×1.25) | 3,337, 9,919, 11,495, 13,071, 15,389 (5★ 14,277–31,891) | 11,495 | 8,650 × 1.25 = 10,810 (+ MAP) | ≈ market → keep |

Result: `kashmir` 8,650 confirmed on the higher side; Kashmir stepping finished. Next audit: Char Dham yatra window when 2027 rates publish (Apr 2027); Rajasthan/Kashmir re-check next season.
Source: https://slicktrip.com/hotels?key=Srinagar,-Jammu-and-Kashmir%3B2027-01-15%3B2027-01-16%3B2%3B0&hotel_class=3,4,5 and …%3B2027-05-15%3B2027-05-16%3B2%3B0&hotel_class=3,4,5

## 2026-12-08 — Kerala (v4.2)
- Munnar 3★ (TravelTriangle 3-star list, Dec travel month, 2 guests, room-only): 9 hotels ₹1,300–₹4,836/night; median range ₹2,200–₹3,190 → with MAP ≈ ₹4,400 → class `kerala` 4,800 (higher side; Thekkady same class). https://traveltriangle.com/3-star-hotels/munnar-kl
- Alleppey houseboat 2026 overnight tariff (12 noon–9 AM, meals on board), 2 pax: 1-BR private Deluxe ₹12,500 / Premium ₹16,000 / Luxury ₹25,000; shared Deluxe ₹7,500 → class `houseboat` 13,500 (tiers: standard 9,450, super 19,575, luxury 35,100 — all ≥ public). https://kayaktip.vercel.app/blog/alleppey-houseboat-price-rate-guide/ (third-party guide; re-check against MakeMyTrip listings next audit)
- Kerala uses the default peak windows (Christmas–New Year peak applies); base set at Kerala high-season (Nov–Feb) level so off-peak months stay on the higher side.

## 2026-12-09 — Goa (v4.3)
Public metasearch (SlickTrip), Calangute, 1 night, 2 adults, 3★+ cheapest room (mostly with breakfast), searched 9 Dec 2026.
| Date | 3–4★ prices ₹/night | Approx. median | Our deluxe (MAP) | Verdict |
|---|---|---|---|---|
| 15 Jan 27 (high season) | 4,711, 4,711, 5,543, 6,467, 6,744, 6,836, 11,178 (5★ 5,912–13,580) | ≈ 6,500 (≈ 7,300 with MAP) | 7,000 (off-peak in our windows) | ≈ market → higher side kept by setting base at season level |
| 15 Jun 27 (monsoon) | 4,434, 4,988, 5,450, 10,162, 11,732 (5★ 5,820–12,379) | ≈ 5,000 (≈ 5,800 with MAP) | 7,000 × 1.25 = 8,750 (Mar 15–Jun 30 default peak) | above market |
→ new class `goa` 7,000; Christmas–New Year Goa week is far above any multiplier (team confirms). Car: Goa tourist taxis (outside cabs restricted) → local_union_factor goa 1.25.
Sources: https://slicktrip.com/hotels?key=Calangute,-Goa%3B2027-01-15%3B2027-01-16%3B2%3B0&hotel_class=3,4,5 and https://slicktrip.com/hotels?key=Calangute,-Goa%3B2027-06-15%3B2027-06-16%3B2%3B0&hotel_class=3,4,5

## Kerala beach class (10 Dec 2026, v4.4) — kerala_beach 5,600
| date checked | stay date | place | public 3★ range (2 adults, 1 night) | 4★+ | source |
|---|---|---|---|---|---|
| 2026-12-10 | 15 Jan 2027 | Kovalam | ₹3,614–5,190 (median ≈ ₹4,600) | ₹7,507 (4★), ₹7,785 (5★) | SlickTrip hotel search (Google Hotels data) |
| 2026-12-10 | 15 Jan 2027 | Varkala | ₹2,039–7,878 (median ≈ ₹4,800) | — | SlickTrip hotel search |
Base 5,600 is above both 3★ medians (higher side); peak ×1.25 only on Suzu's own windows.

| 2026-12-11 | 15 Jan 2027 | Kanyakumari | ₹1,758–3,516 (median ≈ ₹2,100) | — | SlickTrip hotel search → class pilgrim_city 4,000 (higher side) |
| 2026-12-11 | 15 Jan 2027 | Kumarakom | ₹4,630–4,723 | ₹7,131 (4★), lake resorts ₹21k–43k (5★) | SlickTrip hotel search → class kerala_beach 5,600 (between 3★ and 4★; luxury tier ×2.6 ≈ ₹14.6k) |

| 2026-12-12 | Madurai 3★+ (SlickTrip, 15–16 Jan 2027, 2 adults) | ₹3,325–4,803 (3★), 4★ ₹14,224 | class metro 3,500 kept (higher side with ×1.25 peak) |
| 2026-12-12 | Rameswaram 3★+ (SlickTrip, 15–16 Jan 2027, 2 adults) | ₹2,586–5,265 (3★), 5★ ₹10,714 | class pilgrim_city 4,000 |
| 2026-12-13 | Kodaikanal 3★+ (SlickTrip, 15–16 Jan 2027, 2 adults) | 3★ ₹5,997 / 6,089 / 8,856 / 11,439 / 11,624; 4★ ₹7,104–8,211; 5★ ₹8,580–19,189 | new class kodai 6,800 (≈ cheapest 4★; above the cheapest 3★s → higher side) |
| 2026-12-14 | Ooty 3★+ (SlickTrip, 15–16 Jan 2027 and 14–15 May 2027, 2 adults) | Jan: 3★ ₹4,802 / 4,802 / 5,264 / 6,280 / 8,866, 4★ ₹8,497–11,914; May (peak): 3★ ₹4,618–8,035, 4★ ₹5,080–15,054 | Ooty uses class kodai 6,800 (label now 'Tamil Nadu hill resort (Kodaikanal / Ooty)'): above the cheapest 3★s room-only + MAP → higher side; peak ×1.25 in May |
| 2026-12-14 | Coimbatore | — | class metro 3,500 (hub, usually no night) |
| 2026-12-15 | Mysuru 3★+ (SlickTrip, 15–16 Jan 2027, 2 adults) | 3★ ₹2,027 / 3,132 / 3,132 / 4,422 / 4,883; 4★ ₹4,238–5,159 | new class mysuru 4,500 (MAP) |
| 2026-12-15 | Coorg (Madikeri) 3★+ (SlickTrip, same dates) | 3★ ₹1,566 / 2,211 / 4,330 / 4,514 / 4,606 / 5,620 / 6,817; 4★ ₹6,633 | new class coorg 6,200 (MAP) |
| 2026-12-15 | Bengaluru 3★+ (SlickTrip, same dates) | 3★ ₹1,935–2,211; 4★ ₹4,238; 5★ ₹11,055+ | class metro 3,500 (hub, usually no night) |
| 2026-12-16 | Ujjain 3★+ (SlickTrip, 19–20 Jan 2027, 2 adults; 15 Jan = no priced hotels) | 3★ ₹1,656 / 1,932 / 2,484 / 2,484 / 2,668 / 3,128 / 3,588 / 3,680 / 4,232 / 4,232 / 8,187; 4★ ₹8,739 | class pilgrim_city 4,000 (MAP) |
| 2026-12-16 | Omkareshwar (SlickTrip, 15–16 Jan 2027) | 3★ ₹2,116 / 6,807; unrated ₹2,392–5,244 | class pilgrim_city 4,000 (MAP) |
| 2026-12-16 | Maheshwar (SlickTrip, 19–20 Jan 2027, cheapest 6 of 12 only) | unrated ₹552–1,564; 3★ ₹1,748; fort heritage 4★ ₹47,652 | new class mp_heritage 4,000 (MAP) |
| 2026-12-17 | Dwarka 3★+ (SlickTrip, 19–20 Jan 2027, 2 adults) | 3★ ₹1,567 / 1,844 / 2,582 / 2,858 / 2,951 / 3,227 / 4,149 / 4,334; 4★ ₹3,596–7,745 | new class gujarat 4,800 (MAP) |
| 2026-12-17 | Somnath 3★+ (SlickTrip, same dates) | 3★ ₹738 / 1,936 / 2,029 / 3,688 / 3,688 / 3,965 / 5,348 / 5,809 / 8,298; 4★ ₹3,965–10,604 | class gujarat 4,800 (MAP) |
| 2026-12-17 | Sasan Gir 3★+ (SlickTrip, same dates) | 3★ ₹2,582 / 2,951 / 3,504 / 4,241 / 4,518 / 5,625; 4★ ₹4,241–7,561 | new class gir 5,600 (MAP) |
| 2026-12-18 | Shirdi 3★+ (SlickTrip, 20–21 Jan 2027, 2 adults) | 3★ ₹1,476 / 2,398 / 3,228 / 3,505 / 3,597; 4★ ₹2,583–6,641 | new class shirdi 4,800 (MAP) |
| 2026-12-18 | Nashik 3★+ (same dates) | 3★ ₹3,505 / 4,335 / 4,427 / 6,272 / 9,869; 4★ ₹6,456 | new class nashik 6,200 (MAP) |
| 2026-12-18 | Aurangabad 3★+ (same dates) | 3★ ₹2,214 / 3,505 / 4,519; 4★ ₹2,951–12,636 | new class aurangabad 5,400 (MAP) |
| 2026-12-18 | Mumbai Andheri 3★+ (same dates) | 3★ ₹2,401 / 4,526; 4★ ₹2,956 / 6,650 / 10,345 / 11,268 | new class mumbai 8,500 (MAP) |
| 2026-12-19 | Tirupati 3★+ (SlickTrip, 20–21 Jan 2027, 2 adults) | 3★ ₹1,570 / 1,847 / 3,417 / 3,694; 4★ ₹3,325 / 4,433; 5★ ₹6,557+ | new class tirupati 5,400 (MAP) |
| 2026-12-19 | Mahabalipuram 3★+ (same dates) | 3★ ₹3,140 / 3,140 / 4,618 / 6,003 / 11,822; 4★ ₹4,341 / 9,051 / 12,745 | new class mahabalipuram 7,000 (MAP) |
| 2026-12-19 | Chennai 3★+ (same dates) | 3★ ₹2,678 / 3,602 / 5,264; 4★ ₹6,650 / 7,758 | new class chennai 7,500 (MAP) |
| 2026-12-19 | Kanchipuram / Srikalahasti | not searched (visit-on-the-way stops) | existing classes pilgrim_city 4,000 / pilgrim 3,480 |
| 2026-12-20 | Puri 3★+ (SlickTrip, 20–21 Jan 2027, 2 adults) | 3★ ₹2,862 / 2,955 / 3,139 / 3,416 / 3,878 / 6,740 / 7,017; 4★ ₹2,401 / 7,017 / 13,942; 5★ ₹22,991 | new class puri 6,500 (MAP) |
| 2026-12-20 | Bhubaneswar 3★+ (same dates) | 3★ ₹3,878 / 4,248 / 4,432; 4★ ₹4,709 / 5,356 / 6,187; 5★ ₹8,587+ | new class bhubaneswar 6,800 (MAP) |
| 2026-12-20 | Konark | not searched (visit-on-the-way stop) | existing class pilgrim 3,480 |

## 2026-12-21 (v5.5) SlickTrip, 15–16 Jan 2027, 2 adults, 3★+
- Pondicherry: 3★ ₹3,510 / ₹10,067; 4★ ₹4,064, 5,357, 5,542, 7,019, 11,268; 5★ ₹10,437+ → new class pondicherry 6,500 (higher side).
- Tiruvannamalai: 3★ ₹1,570–4,064; 4★ ₹3,879, 9,790 → pilgrim_city 4,000 (higher side of 3★).

## 22 Dec 2026 — Thanjavur & Trichy (v5.6), SlickTrip public listings, 15–16 Jan 2027, 2 adults, 3★+
- Thanjavur: 3★ ₹1,850–3,052 (median ≈ ₹2,400); 4★ ₹3,607–8,601 (Tanjore Inn 3,607, La Orchid 3,699, Lakshmi 4,809, Sangam 8,601).
- Trichy: 3★ ₹2,127–5,826 (median ≈ ₹3,500); 4★ ₹4,439–6,566 (Hotel Tamilnadu Rockfort 4,439, Red Fox 6,566).
- Decision: both use class pilgrim_city (deluxe 4,000) — above the 3★ medians, inside the 4★ band → higher side kept, no new class.

## 24 Dec 2026 — Hampi / Badami (new class `hampi` 5,400 deluxe MAP)
SlickTrip (Google Hotels data), 15–16 Jan 2027, 2 adults, room only:
- Hampi 3★+: ₹1,300 (homestay) · ₹1,857 · ₹3,528 (Rocky GH 4★) · ₹5,292 (Hampi Delmont Resort, most reviewed) · ₹6,313
- Badami: ₹2,228 (Rajsangam 3★) · ₹2,971 (Clarks Inn 3★, breakfast) · ₹4,270 (Badami Court 3★) · ₹5,292 (Heritage Resort 3★) · ₹5,663 (Krishna Heritage 3★)
→ 3★ with breakfast + dinner ≈ ₹4,000–6,000; class set at 5,400 (higher side).

## Statue of Unity / Ekta Nagar — 25 Dec 2026 (SlickTrip, 15–16 Jan 2027, 2 adults, room only)
- 3★: Scenic Unity ₹3,156 · Stature Inn ₹3,527 · Fortune SoU ₹6,312 · Ramada Encore ₹7,333; 4★: D Square ₹4,548 · Fern Sardar Sarovar ₹9,468; 5★ Vivanta ₹10,210 → class sou 6,000 (MAP, higher side).

## Pune + Bhimashankar (28 Dec 2026, v6.2) — SlickTrip public listings, 15–16 Jan 2027, 2 adults, room only
- Pune 3★+: St Laurn Koregaon Park 4★ ₹2,888 · Sorina Hillside 3★ ₹3,168 · Lemon Tree Viman Nagar 4★ ₹6,242 · Lemon Tree Premier 5★ ₹6,615 · Corinthians 5★ ₹7,733 → new class **pune 6,000** (higher side; MAP included in our rate).
- Bhimashankar: Yug Lodging ₹3,168 · NS Dosti Farm ₹3,447 · Blue Mormon Jungle Resort ₹5,031 · Nirvana Jungle Resort ₹5,404 · Mountain Majesty ₹5,963 · Eshi ₹9,223 → new class **bhimashankar 5,000** (pilgrim 3,480 would be below market).

## Hubballi + Gokarna (29 Dec 2026, v6.3) — SlickTrip public listings, 15–16 Jan 2027, 2 adults, room only, 3★+
- Gokarna (private rooms): Hotel Om International 3★ ₹3,657 · Arthigamya Spa & Resort 3★ ₹5,532 · Kudle Beach View Resort 3★ ₹6,282 · Stone Wood Premier 4★ ₹9,001 (hostel dorm prices ignored) → new class **gokarna 6,800** (MAP, higher side).
- Hubballi: The Bliss 3★ ₹2,344 · Hans 3★ ₹2,813 · Aashray Inn 3★ ₹3,282 · President 4★ ₹4,032 · Naveen 4★ ₹4,219 · Denissons 5★ ₹6,751 → stays in class **metro 3,500** (MAP on top of room-only medians ≈ at market).

## Chikmagalur (30 Dec 2026, v6.4) — SlickTrip public listings, 15–16 Jan 2027, 2 adults, room only, 3★+
- Silver Suite 3★ ₹1,684 · Tresca 3★ ₹2,619 · Rangi Taranga 3★ ₹3,181 · Chirooss Homestay 3★ ₹4,023 · Hotel Aadrika 3★ ₹4,210 · Punam Paravasha Resort 3★ ₹4,490 · Gateway Chikmagalur 4★ ₹18,804 → reuse class **coorg 6,200** (MAP, deluxe) — above the 3★ spread, below the one 4★ resort = higher side. No new class.
| 2026-12-31 | Murudeshwar (class gokarna 6,800 reused) | SlickTrip 15–16 Jan 2027, 2 adults: guest houses/3★-type ₹2,251–3,845, RNS Residency 4★ ₹5,720 (room, breakfast at some) | slicktrip.com hotels search "Murudeshwar, Karnataka" | gokarna 6,800 stays above market ✓ |

## Udupi / Mangaluru (v6.6, 1 Jan 2027) — SlickTrip, 15–16 Jan 2027, 2 adults, 1 night, 3★+, INR
- Udupi/Manipal: 3★ ₹2,432 (Sri Krishna Residency), ₹2,900, ₹3,555, ₹3,929 ×3, ₹7,672 (Udupi Inn); 4★ ₹6,081 (Fortune Valley View), ₹7,391 (Paradise Isle Beach, Malpe), ₹8,888 (Country Inn Manipal).
- Mangaluru: 3★ ₹2,058, ₹3,087, ₹3,555, ₹5,894 (Summer Sands beach); 4★ ₹4,771 (The Sea View), ₹4,865, ₹5,146 (Avatar).
- Search URL: https://slicktrip.com/hotels?key=Udupi,-Karnataka%3B2027-01-15%3B2027-01-16%3B2%3B0&hotel_class=3,4,5
- New class `udupi` 5,400 (deluxe, MAP, double) — above the 3★ median (~₹3,600 room+breakfast) + MAP, on the higher side. Mangaluru uses the same class (metro 3,500 would be below Mangaluru 3★ with dinner).

## Dharmasthala / Kukke Subramanya (v6.7, 2 Jan 2027) — SlickTrip, 15–16 Jan 2027, 2 adults, 1 night, INR
- Dharmasthala/Ujire: ₹2,337 (Aananda 4★), ₹3,179, ₹3,272, ₹3,553 (Ocean Pearl Ujire), ₹4,955, ₹5,516.
- Kukke: ₹2,150, ₹2,244, ₹2,337, ₹2,898, ₹3,085 (Dwara 3★), ₹4,674, ₹5,609 (Aurum 4★).
- Both use class `udupi` 5,400 (deluxe, MAP, double) — above the ~₹3,000 medians incl. dinner → higher side.
