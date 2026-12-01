# Suzu Assistant: website chat + voice trip helper

**Live since 13 Oct 2026, ~22:35 IST.** Sushil asked for it and approved it in chat.

**Version: v1.11 LIVE** (JS `f1fac3d4…`, 90.8 KB, loader `?v=1.11`; deployed by the scheduled run 1 Dec 2026, 10:21 UTC, release `2026-12-01-assistant`).
- v1.10 (`409b1f40…`) is now the server backup `suzu-assistant-previous.js`.
- **Scheduled deploys work (since 24 Nov):** the repo is in this task's sources, so the clone + `queue_release.py --push` path succeeds from the scheduled run.
- Run logs: `runs/`. Tool scout: `tool-scout.md`.

## What it is (v1.0 base; v1.1–v1.11 additions in runs/)
- A floating **"Hi, I'm Suzu"** button sits bottom-left on the homepage, above the Get Free Quote / WhatsApp / Call bar.
  - About 4.5 s after load, a greeting bubble shows once per session.
  - On phones the button shrinks to just the avatar after scrolling.
- The chat panel works by voice 🎙 or by typing, in Hindi or English. The हिं/EN toggle is remembered, and typing in Devanagari switches the chat to Hindi.
- It understands place (Himachal → Manali/Shimla/Spiti…, Kashmir, Ladakh, Uttarakhand/Char Dham, Rajasthan, Goa, Kerala, Varanasi), month, days, budget, who is travelling and number of people.
  - It shows the 3 best-matching trips from `nz-data`, with the published "from ₹" price or "Price on request".
  - Each trip has two buttons: View, which opens the homepage trip sheet, and "I like this".
  - It asks one missing detail at a time: month → days → who.
- **v1.1:** cab routes go to the exact `/cabs/` page; a new destination starts a fresh trip; price intent; word-boundary fixes; 44 px phone targets.
- **v1.2:** 📖 links to adventure, mountain and pilgrimage guide pages; 🌏 links to `/<country>-tour-packages/`; an honest reply for India places with no listed trip; "Also asked" in the lead.
- **v1.3:** all 40 live `/cabs/` pages are matched, including Char Dham taxi; 44 px targets everywhere.
- **v1.4:** 43 `/cabs/` pages (Katra ×2, Dalhousie); Hindi → English switch-back; 44 px language buttons on phones.
- **v1.5 (folded into v1.6):** 50 `/cabs/` pages (Jaipur, Vrindavan, Kathgodam–Nainital, 12/17-seater, Urbania, Ertiga); vehicle name in cab card and lead.
- **v1.6 (live 13 Nov):** 52 `/cabs/` pages (+ Fortuner on rent, Dehradun/Jolly Grant airport taxi).
- **v1.7 (live by 20 Nov):** 59 `/cabs/` pages; single dham → Haridwar→Kedarnath/Badrinath page; airport name on the cab card; leads from cab chats tagged "Cab …".
- **v1.8 (live by 24 Nov):** 62 `/cabs/` pages (+ amritsar-to-dharamshala, manali-taxi-package, one-way-taxi-delhi); "taxi package" counts as a cab ask; inputs 49 px on phones because the homepage uses `html{zoom:0.9}` there.
- **v1.9 (live 24 Nov):** 65 `/cabs/` pages (+ chandigarh-to-delhi-taxi, mussoorie-taxi-service, pathankot-taxi-service); "I kept the month from before: May — tap to change it" with month chips; a named place outweighs a month mismatch.
- **v1.10 (live 28 Nov):** all 69 sitemap `/cabs/` pages (+ dalhousie/haldwani/katra/leh taxi-service); 🚗 Sedan / SUV / Innova / Tempo chips after a cab answer; a typed car or date right after a cab answer is noted on that route and sent in the lead (destination, "Cab route asked … · car · date", `travel_date`, WhatsApp text); liking a trip card after a cab chat makes the lead about that trip.
- **v1.11 (live 1 Dec):** all 72 sitemap `/cabs/` pages (+ chandigarh-to-kasol-taxi, haridwar-to-rishikesh-taxi, kalka-taxi-service); 📅 Today / Tomorrow / This weekend / Next week chips once the car is known (and right after vehicle-page answers); "kal / tomorrow / aaj / parso / weekend / next week" are resolved to a real date in the note and lead, e.g. `kal (Wed 2 Dec)`.
- **Lead:** name + WhatsApp number go to the same WordPress handler as the planner (`suzu_submit_landing_form`).
  - destination = `SUZU ASSISTANT 🤖 …`; the message carries the trip summary, liked trip, trips shown and the chat lines.
  - It also fires the Google Ads lead conversion `SPBwCPbf_9saEMXRs49A`.
  - Only one lead is sent per page visit; after that it offers a WhatsApp deep link.
- **Built-in answers:**
  - booking/payment terms (token advance, balance before the trip, non-refundable, one date change within 6 months, Razorpay / bank / UPI)
  - HP Tourism registration
  - cabs (`/cabs/…`)
  - weather (scrolls to `#himachal-weather`)
  - snow (scrolls to `#nz-snow`)
  - talk to a human (WhatsApp, call, call-back form)
- **Rule-based:** there is no paid AI yet, so it costs ₹0. Speech-to-text comes from the visitor's own browser: Chrome, Edge, Android and Safari. Firefox gets text chat only.

## Files and lanes
- `public_html/suzu-assistant.js`: the whole assistant (CSS + DOM + logic). Sizes: v1.1 61 KB; v1.2 80 KB; v1.3 80.6 KB; v1.4 81.2 KB; v1.5 82.4 KB; v1.6 82.9 KB; v1.7 84.3 KB; v1.8 85.0 KB; v1.9 85.7 KB; v1.10 89.5 KB; v1.11 90.8 KB.
  - Owner: **Suzu Assistant Improvement Agent**.
  - It is served with `cache-control: max-age=7 days`, so **every update must bump `?v=` in the loader.**
  - The Project copy `suzu-assistant.js` is live v1.11 (synced 1 Dec). Live is the truth.
- `public_html/index.html` holds only the loader, `<script id="nz-sa-loader">` before `</body>`. It loads the file 1.2 s after window load, so there is no cost to first paint.
  - The homepage agent keeps this block as it is.
  - The assistant agent may change only the `?v=` value inside it.
  - Note: on phones the homepage sets `html { zoom: 0.9 }`, so a 48 px target shows as 43 px. Use ≥49 px min-height for phone targets.
- Build script for the loader: `enh-2026-10-13sa.py`. Test hooks: `window.SuzuAssistant.{open,close,say,parse,best,intent,cab,guide,abroad,version}`.
- Test harness (Playwright, stubs beacon + admin-ajax, 28 steps incl. car-chip and date-chip clicks, desktop + Pixel 7): `releases/2026-12-01/test.js` (`node test.js <js|live> <tag>`). Rebuild v1.11 from v1.10: `releases/2026-12-01/build111.py`.
- Deploys go through the deploy-static queue (`claude/ops/deploy-static.md`).

## Live hashes
- 1 Dec: suzu-assistant.js `f1fac3d4242f1148…` (v1.11); index.html `886e553f533ac24a…` (base `cb0b03fe…` + `?v=1.11`). Backup `suzu-assistant-previous.js` = `409b1f40…` (v1.10).
- 28 Nov: suzu-assistant.js `409b1f409913495c…` (v1.10); index.html `c351b1d8256a419f…` (base `ce9b6718…` + `?v=1.10`).
- 24 Nov: suzu-assistant.js `4711788c5ba4a085…` (v1.9); index.html `d8560d45fd66b855…`.
- 20 Nov: suzu-assistant.js `f77e6ede50824dd4…` (v1.7); index.html `82e68d260d80f37c…`.
- 17 Nov: suzu-assistant.js `ed8382d59a145c0c…` (v1.6); index.html `744dd587e2995bef…`.
- 13 Nov: v1.6 deployed (interactive).
- 10 Nov: suzu-assistant.js `69ebba6ddd4f022c…` (v1.4, unchanged); index.html `a1f79450870ef3f1…`.
- 6 Nov: suzu-assistant.js `69ebba6ddd4f022c…` (v1.4); index.html `2daf6bef28501127…`.
- 27 Oct: suzu-assistant.js `907b150fbcd518a6…` (v1.3); index.html `67bc93fd40ea779f…`.
- 23 Oct: suzu-assistant.js `454dedaf758dc0eb…` (v1.2).
- 21 Oct: index.html `090725a035466d97…`, suzu-assistant.js `e73f61e5…` (v1.1).
- 13 Oct: index.html `7fad57ac7d86d2cd…`, suzu-assistant.js `5f8cff12853c9200…`.

## Rollback
- JS: queue the bytes of `suzu-assistant-previous.js` as a `suzu-assistant.js` release and bump `?v=`.
- Whole assistant: delete just the `<script id="nz-sa-loader">…</script>` block (homepage lane, with approval).

## Roadmap and costs (agreed plan, 13 Oct 2026)
1. **v1 rule-based** (live): ₹0.
2. **Real AI brain:** Claude Haiku 5.5 behind a small WordPress plugin endpoint (PHP proxy).
   - The API key stays on the server. It needs per-IP rate limits, a max-tokens cap, a knowledge pack (trips, policies, cab routes, FAQs) and chat logs in WordPress for review.
   - Price: $0.10 per million input tokens and $0.50 per million output tokens. That is about ₹0.5–1 per chat (8 turns), or roughly ₹500–1,000 for 1,000 chats a month.
   - **Needs from Sushil:** an Anthropic API key with prepaid credit (console.anthropic.com), and OK to install the plugin.
3. **WhatsApp automation** (auto-reply, lead handoff, follow-ups): a BSP such as AiSensy plus Meta per-message fees.
   - AiSensy Basic is ₹1,500/month. Its new AI Agent add-on is ₹1,350/month (6 Nov).
   - Interakt starts from ₹999/month (30 Oct; Hindi not confirmed). Wati ₹2,999/month + Astra AI ~₹8,800/month (20 Nov).
   - See `tool-scout.md`. It also needs Meta Business verification and a number decision.
4. **Voice-call AI agent:** later. It costs per minute (Sarvam ~₹3.5/min, Gupshup ₹3.5/min with WhatsApp voice, Bolna ~₹5.5/min, Ringg ₹6/min + telephony) and only makes sense after steps 2–3 prove themselves.
