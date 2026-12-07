# East, North-East & UP State Sprint — PLAN (built 30 Nov 2026, updated 7 Dec 2026)

Runs daily 13:43 IST. Rotation = day-of-month mod 5: 0 Sikkim · 1 Darjeeling & Kalimpong · 2 Meghalaya + Assam · 3 Uttar Pradesh · 4 Odisha & rest of East/NE (Arunachal, Nagaland).
Volumes: Google Keyword Planner, India, English, avg monthly (cust 1172710099), pulled 30 Nov 2026. "↑" = Nov higher than avg (season rising).
Coverage check 30 Nov (WP search): NO Indian-audience destination page exists for any East/NE place. Existing, don't duplicate: /india-tours/darjeeling-sikkim-tour/ (Inbound, foreign), /india-tours/kaziranga-national-park/ (Inbound, page 26890, found 2 Dec), /mountains-of-india/sikkim/ + /kangchenjunga/ + /arunachal-pradesh/ (Mountain), /india-tours/varanasi-trip-guide/, /varanasi-ganga-aarti/, /sarnath/, /varanasi-spiritual-cultural-guide-2026/ (8623, 3-day plan), /delhi-to-varanasi-for-foreigners/, /agra-fort/, /things-to-do-in-agra/, /mehtab-bagh/, golden-triangle-* (Inbound), /tours/spiritual-journey-varanasi-ayodhya-prayagraj-tour-package/ (product, no visible price → link it), pilgrim: /pilgrimage-tours/ayodhya-ram-mandir/, /jagannath-puri/, /12-jyotirlinga/kashi-vishwanath/, /banke-bihari/, /prem-mandir/, /51-shakti-peeth/, /kamakhya/, /dakshineswar/. Hornbill already mentioned in /india-festival-calendar-2027/ and /best-places-to-visit-in-december-in-india/.
Live Desk asked (PLAN 30 Nov): sikkim permit, arunachal ILP, sela pass = East lane → East owns them (rows S3, O4, O5).
Prices: no East/NE price on any Suzu page → "price on request — costed quote in 24 hours" until Sushil approves one.
Photos: Wikimedia API 429 / Commons fetch blocked from the cloud runner (2–4 Dec) → Pexels via wp_upload_media_from_url (images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?w=1600; portrait shots need max_width 1280 + max_kb 350) works; find ids with WebSearch allowed_domains pexels.com. Used: 26899 Nohkalikai (M1), 28312 Lyngksiar falls (M2).
Fact sources that worked: incredibleindia.gov.in, apps.odishatourism.gov.in, gangtokdistrict.nic.in (5 Dec), darjeeling.gov.in (/how-to-reach/, /tourism/festivals/ via curl, 6 Dec), en.wikipedia raw (`/w/index.php?title=X&action=raw` via curl; IMD 1991–2020 climate boxes — Shillong + Cherrapunji have them), our own pages via curl. sikkimtourism.gov.in and meghalayatourism.in are JS-only (empty via curl). IndexNow (Rank Math endpoint) 404 — note, don't retry.

Priority: P1 = build next (volume × intent × season now), P2 = next 2–3 weeks, P3 = later/summer planning (Feb–Mar).

## 0 Sikkim
| # | Canonical URL (post) | Cluster / main queries (vol) | Status | Pri |
|---|---|---|---|---|
| S1 | /lachung-yumthang-valley/ (post 26465) | lachung 60.5k↑ · yumthang valley 40.5k · zero point, lachung in december | LIVE 30 Nov | P1 |
| S2 | /places-to-visit-in-sikkim/ (post 27822) | places to visit in sikkim / sikkim tourist places 40.5k↑ (+ 7-day plan) | LIVE 5 Dec | P1 |
| S3 | /sikkim-permit/ | sikkim permit 2.4k · nathula pass permit 2.9k · how to reach sikkim 880 | todo | P1 |
| S4 | /sikkim-in-december/ (+ jan/feb sections) | sikkim in december 1.3k↑(Nov 3.6k) · gangtok in december 720↑ · sikkim in january 480↑ | todo — next Sikkim turn (10 Dec); link from /darjeeling-in-december/ + /meghalaya-in-december/ (snow FAQ mentions North Sikkim) | P1 |
| S5 | /gangtok-tourist-places/ | places to visit in gangtok / gangtok tourist places 22.2k↑ · how to reach gangtok 720 | todo | P2 |
| S6 | /zuluk-silk-route/ | zuluk 22.2k↑ | todo | P2 |
| S7 | /sikkim-trip-cost/ + itinerary 7 days | sikkim trip cost 720 · itinerary 7 days 210 · tour package 27.1k (commercial, link to quote) | todo | P2 |
| S8 | /best-time-to-visit-sikkim/ | 12.1k | todo | P3 |
| S9 | /pelling-tourist-places/ | 3.6k | todo | P3 |

## 1 Darjeeling & Kalimpong
| D1 | /places-to-visit-in-darjeeling/ (post 26694) | places to visit in darjeeling / tourist places 49.5k↑ | LIVE 1 Dec | P1 |
| D2 | /darjeeling-in-december/ (post 28080, +jan section) | darjeeling in december 1.9k↑(Nov 4.4k) · january 880↑ | LIVE 6 Dec | P1 |
| D3 | /darjeeling-toy-train/ | darjeeling toy train 14.8k (timings/fares = check Live Desk first) | todo — next Darjeeling turn (11 Dec) if Live Desk hasn't built it; else D4 | P2 |
| D4 | /best-time-to-visit-darjeeling/ | 22.2k | todo | P2 |
| D5 | /darjeeling-trip-cost/ + 3-day plan | darjeeling trip cost 2.4k · tour package 18.1k · darjeeling gangtok package 1.3k | todo | P2 |
| D6 | /kalimpong-tourist-places/ | 8.1k | todo | P3 |

## 2 Meghalaya + Assam
| M1 | /places-to-visit-in-meghalaya/ (post 26900) | places to visit in meghalaya / tourist places 40.5k↑ | LIVE 2 Dec | P1 |
| M2 | /meghalaya-in-december/ (post 28313, +Nov–Feb weather table) | meghalaya in december 1.3k↑(Nov 3.6k) · shillong in december | LIVE 7 Dec | P1 |
| M3 | /mawlynnong-village/ | mawlynnong 49.5k↑ | todo — next Meghalaya turn (12 Dec) | P1 |
| M4 | /dawki-river/ | dawki river 33.1k | todo | P2 |
| M5 | /shillong-tourist-places/ | 18.1k + places to visit in shillong 6.6k · cherrapunji 6.6k | todo | P2 |
| M6 | /best-time-to-visit-meghalaya/ + trip cost | 22.2k · trip cost 1.0k · tour package 18.1k | todo | P3 |
| A1 | Kaziranga | kaziranga national park 110k↑ · safari booking 3.6k↑ | COVERED by Inbound /india-tours/kaziranga-national-park/ (26890) — link only, don't duplicate | — |
| A2 | /places-to-visit-in-assam/ | 22.2k | todo | P3 |

## 3 Uttar Pradesh (temples → Pilgrim; foreign Agra → Inbound)
| U1 | /places-to-visit-in-varanasi/ (Indian, day plan) | places to visit in varanasi / tourist places 49.5k↑ · trip cost 880 · itinerary 2 days 390 | todo — first check cannibalisation vs 8623 varanasi-spiritual-cultural-guide-2026 (3-day plan) + /india-tours/varanasi-trip-guide/ (foreign); if 8623 ranks, deepen-link instead. CEO 5 Dec: still "missing" → next UP turn (8 Dec) | P1 |
| U2 | /places-to-visit-in-ayodhya/ (post 27127) | 27.1k↑ · ayodhya trip plan 390 (links Ram Mandir pilgrim page) | LIVE 3 Dec | P1 |
| U3 | /places-to-visit-in-agra/ (Indian, 1-day plan) | 40.5k↑ (link /agra-fort/, /things-to-do-in-agra/, /taj-mahal-tickets/; Taj tickets = Live Desk) | todo | P2 |
| U4 | /places-to-visit-in-prayagraj/ | 6.6k↑ | todo | P2 |
| U5 | /mathura-vrindavan-tourist-places/ | 5.4k (link Banke Bihari/Prem Mandir) | todo | P3 |
| U6 | /varanasi-in-december/ | 210↑ (Nov 480) | todo | P3 |

## 4 Odisha & rest of NE
| O1 | /konark-sun-temple/ (monument, timings, ticket) | konark sun temple 450k (ASI monument, not a pilgrim temple — check Pilgrim/Live Desk first). Note 4 Dec: online ₹35 / cash ₹40 not on an ASI page we could open — find asi.nic.in source first | todo | P1 |
| O2 | /places-to-visit-in-puri/ (post 27331) | places to visit in puri 27.1k↑ · puri in december | LIVE 4 Dec | P1 |
| O3 | /places-to-visit-in-bhubaneswar/ + odisha tourist places | 33.1k each | todo | P2 |
| O4 | /arunachal-inner-line-permit/ | arunachal pradesh inner line permit 9.9k↑ | todo — next Odisha/NE turn (9 Dec) | P1 |
| O5 | /tawang-tourist-places/ (+ Sela Pass status) | tawang tourist places 5.4k↑ · places to visit in arunachal 27.1k · sela pass 33.1k (Live Desk asked) | todo | P2 |
| O6 | /hornbill-festival/ (2026 dates live now, 2027 after) | hornbill festival 40.5k↑ · 2026 6.6k (Nov 40.5k) — festival ends 10 Dec → skip 2026; build 2027 page in autumn 2027 | deferred | P3 |

## Rules of thumb
- Winning type for Suzu: month guides, permits/how-to-reach, trip cost, "places to visit" with a day plan, monument facts. Answer-first + tables + FAQ + enquiry CTA.
- Category: cat 76 used for all East posts (S1, S2, D1, D2, M1, M2, U2, O2).
- wp_create_post makes a long slug from the title → set slug with wp_update_seo_meta right after (old slug 301s automatically).
- Before a wp_replace_in_post link-in, confirm the phrase is in VISIBLE HTML (not only inside FAQ JSON-LD — inserting <a> there breaks the JSON). Use dry_run first.
- Never write "guaranteed" even as "never guaranteed" (banned word) — say "no one can promise".
- Theme header "24/7" badge + footer "most trusted" are site-wide theme text (already on hand-off board for Sushil) — not ours.
- Track C backlog: DONE 6 Dec 26694→27822 + 26694→28080; DONE 7 Dec 26900→28313 + 26900→27822. Still open: 27127 Ayodhya → 27331 Puri ("more East India" line); 28080 Darjeeling-in-Dec → 28313 Meghalaya-in-Dec.
- Sunday (Track D): measure S1, S2, D1, D2, M1, M2, U1, U2, O2 in Google India on 13 Dec.
