# Suzu Assistant run: Fri 1 Jan 2027 (~15:45 IST, scheduled) — v1.20 LIVE

## Live check
- Live JS 564d35aa… (v1.19) = 29 Dec build; loader ?v=1.19; live index c79c10c1…. Project JS copy is older (Project full); live is the truth.
- Baseline live test (37 phrases, desktop + Pixel 7): 0 errors, no overflow, no <44 px, lead OK.
- Gaps found:
  - BUG: "khatu shyam darshan", "kainchi dham", "hemkund sahib" after a Goa chat → "Goa Pilgrimage".
  - "mehandipur balaji", "baba balak nath", "sabarimala", "sammed shikharji", "sach pass pangi" → not understood.
  - "शिरडी साईं बाबा" → Himachal Shakti Peeth cards.
  - 61 live /pilgrimage-tours/ pages and 12 /adventure/ pages were never linked.
  - 7 new /cabs/ pages went to the reverse or generic page.

## Changed (v1.20, build120.py)
1. 60 temple / yatra guide links + 2 Jain tirths. Temples with no ready trip (Rajasthan Balaji/Khatu, Maharashtra, South, East, Hemkund, Kailash) get the honest "no ready-made trip, team makes a custom plan" reply + guide + Ask-the-team.
   Himachal temples (Balak Nath, Baglamukhi, Baijnath, Kangra Devi, Manimahesh, Shrikhand, Hidimba) → Himachal, with pilgrimage trips first. Kainchi → Nainital; Gangotri/Yamunotri/Panch Kedar/Mansa Devi/Kumbh → Uttarakhand. These show the "not a fixed package" note. Prayagraj → Varanasi trip.
2. 8 Himachal spot pages: Jispa, Baralacha/Suraj Tal, Sach Pass/Pangi, Vashisht, zorbing/ATV, Van Vihar, Waichin, Yulla Kanda. Also treks near Kasol/McLeodganj/Shimla and winter treks. Kinner Kailash → Kinnaur trips.
3. Cabs: all 103 sitemap pages (+ amritsar-to-chandigarh, katra-to-srinagar, leh-to-manali, mussoorie-to-dehradun, rishikesh-to-mussoorie, srinagar-to-jammu, kasauli-taxi-service).
4. Bug fix: a temple/yatra ask after a Goa/Kerala/Ladakh chat starts fresh.
- All 80 new URLs returned 200 today. JS e26bbd9b2a9cc6521682186c431ec90b3c8f324e49df14feb5b76ad227984f83 (194,932 B).

## Tests
- ph4.json: 55 phrases (Hindi/English/Hinglish, incl. the 8 standard ones + nonsense) × desktop 1440×900 + Pixel 7, local and LIVE.
  - Only the nonsense phrase was not understood. 0 page errors, no overflow, no <44 px.
  - Bad number blocked (0 beacons). Good number → 1 stubbed beacon: action suzu_submit_landing_form, dest "SUZU ASSISTANT 🤖 …", v1.20. 0 real admin-ajax calls. No real lead sent.
  - Live vs local: 0 differences.
- Regression: ph2.json (45 phrases of 29 Dec) vs the 29 Dec live result. The only changes are the intended new guide links. One Bir card difference was a capture-timing effect; a re-test shows the cards.

## Deploy: LIVE
- Release 2027-01-01-assistant deployed 10:39:09 UTC, attempt 1, exit 0.
- Base js 564d35aa…; index c79c10c1c892bc40b22b21ea8bf045c357ae83007597989214e22c431ee726ea → 4ac148b8d622883a013708143961f9f3e19d28638df15f94c66c736baf0092a6 (only ?v=1.19→1.20).
- Live JS sha = e26bbd9b…; backup suzu-assistant-previous.js = 564d35aa (v1.19, verified).
- Note: add_repo was not in this session's tools; the clone of the deploy-static branch worked without it.

## Tool scout (Friday)
- No change: own Haiku brain for the website; for WhatsApp, Meta Business AI first, AiSensy as fallback.
- New rows in tool-scout.md: ElevenLabs Agents (₹528/mo Starter, widget + WhatsApp + voice; Hindi not named); Ominiflow (₹15,000/yr, zero Meta markup, no AI).

## Next
1. Size 195 KB raw: move the GUIDE/cab tables to lazy JSON, or minify.
2. v2 AI-brain plugin draft (still pending).
3. Possible: link the 80 /mountains-of-india/ pages for peak names (low lead value).
4. A "who" carried over from an earlier topic (e.g. Pilgrimage → Jispa) can pick odd cards. Consider clearing "who" when the guide type changes.
