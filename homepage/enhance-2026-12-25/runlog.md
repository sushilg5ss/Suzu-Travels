# Homepage run 25 Dec 2026 — LIVE 23:36 IST
- Base 27df7f7f37c0e89c8f7840052765edd0ea1b74afc6cef11f2786677cb23bdaeb (= Interactive 2026-12-25-ladakh-bike). Nothing queued. Built on live.
- deploy-static `2026-12-25n-homepage` deployed 18:06:21 UTC, attempt 1, exit 0. Live = after e83a59cd149c979ac3d24cd51c671efe561cc0ca7f4bbd9b583d418ccc3e9f64 (897,482 B), plain + ?nc. index-nz-previous.html = 27df7f7f (verified).
- Same release: suzu-nz-trips.json d3f55d23 → 9f52323f; index.md f85d4fa0 → 325b1ebb (only the trip tables re-generated; Interactive's visitor lines kept).

## Changed (enh-2026-12-25.py)
1. +4 priced trips from Sushil's 23 Dec price list (topics/suzu-price-list.md), each rate checked on its live page tonight: Manali from Chandigarh 3N/4D ₹9,999 · Romantic Shimla Manali (honeymoon) from Chandigarh ₹19,999 · Shimla Manali honeymoon from Delhi ₹20,499 · Kashmir & Vaishno Devi with houseboat 6N/7D ₹24,999. nz-data + static cards + region counts (69 / Himachal 22 / Kashmir 9) + quiz count + cost tool (now every priced trip, cheapest first) + sheet details (itinerary/highlights/inclusions parsed from the tour pages).
2. NEW #nz-jf "January & February 2027" card under #nz-ny: snow trips, dates (Lohri 14 Jan, Winter Carnival 8–12 Jan, Republic Day 26 Jan, Magh Mela from 15 Jan, Mahashivratri 6 Mar — dates from our own pages), warm escapes, month guides; button = Snow + month filter. Shown 20 Dec–Feb IST; subtitle switches after 5 Jan. 28 links (1 new: gulmarg-in-february), all 200/index/self-canonical.
3. #nz-pop: Himachal hub "from ₹12,499" → ₹9,499 (hub page now says so); checked date → 25 Dec.

## Data freshness
28 nz-data prices = price list (0 drift). Pages re-checked: manali-chd 9,999, romantic 19,999, honeymoon-delhi 20,499, kashmir-VD 24,999, eccentric-kinnaur 24,999, unforgettable 18,499, himachal-amritsar 23,999, attractive-manali 12,999, shimla-manali pkg 12,499, chd-shimla 9,499, dharamshala 16,499, mcleodganj 14,500, kullu honeymoon 12,999, manali taxi 1,999, Kashmir hub 16,999. Spiti card "from ₹28,500" links an archive with no visible price — left, review.

## Speed (Playwright lab, Pixel 7, median of 3)
before FCP 308 / LCP 580 / TBT 9 / CLS 0.0009 / DOM 11,521 · after 296 / 568 / 8 / 0.0009 / 11,746. Same.

## Checks
PARITY PASS (links 1998→2006, headings 186→190, JSON-LD 4). Local + LIVE 1440 / Pixel 7: 0 page errors, 1 H1, overflow 0, tp-engine above fold + Plan my trip → /plan-your-trip/, Book Now popup, Himachal filter 22, Under ₹15k shows Manali ₹9,999, 2-adult toggle ₹19,998, 4 new deep links open the sheet with WhatsApp + peak price, #nz-jf fits on phone (first build overflowed — fixed before deploy), min tap 44. Dates tested 10 Dec / 25 Dec / 2 Jan / 10 Jan / 14 Feb / 5 Mar. Weather chip #nzw-chip is made by nzw-js at runtime (not missing). Leads stubbed. Console: Tawk CORS only.
- WhatsApp 9816746566 is correct (Sushil, 20 Dec) — closes the 23n open note.

## Rollback
Queue https://suzutravels.com/index-nz-previous.html (= 27df7f7f) as index.html with --base e83a59cd149c979ac3d24cd51c671efe561cc0ca7f4bbd9b583d418ccc3e9f64 --backup index.html=index-nz-previous.html. Old trips JSON / index.md: trips.json d3f55d23 / index.md f85d4fa0 in this folder's git history (base files of this release).

## Next
1. After 6 Jan #nz-ny hides itself; remove its markup in Feb. 2. Add the new trips to #nz-lw weekend tabs (Manali ₹9,999 for Lohri / Republic Day). 3. #nz-pass "checked <date>". 4. Spiti card price source.
