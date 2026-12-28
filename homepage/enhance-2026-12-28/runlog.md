# Homepage run 28 Dec 2026 — LIVE 23:22 IST
- Base 483807ee21c05d48b5848465ce765984aef561ac60b4430696a1d69faf9ed8c2 (= Trip Planner v6.2 sync, 28 Dec 12:26). Nothing queued. Built on live.
- deploy-static `2026-12-28n-homepage` deployed 17:52:30 UTC, attempt 1, exit 0. Live = after e0678c6d3f8f66e8f80b6827b085056965fd2564adc855bb1747d6ab5a16af12 (917,458 B), plain + ?nc. index-nz-previous.html = 483807ee (verified).

## Changed (enh-2026-12-28.py)
1. #nz-lw long-weekend tabs: rates were typed into the HTML on 18 Dec, so 15 rows still said "Price on request" although the trips got approved prices on 26 Dec (Udaipur 2N ₹7,999, Corbett ₹14,500, Goa weekend ₹8,499, Udaipur–Kumbhalgarh ₹12,999, Udaipur–Mount Abu 3N ₹12,999, Glimpses of Ladakh ₹24,500). Now nz-lw-js reads #nz-data (once, on idle or first tab tap) and prices each row for the break's first day with the trip sheet's rule (peak ×1.25, Math.round). Static HTML refreshed too (crawl/no-JS). Tested with a changed nz-data price: tab follows the data.
2. Manali from Chandigarh 4D/3N ₹9,999 added first in the Lohri (14–17 Jan) and Republic Day (23–26 Jan) tabs (25n idea 2). Click opens the sheet at the Lohri date rate ₹9,999 + WhatsApp.
- No head/CSS change, no new request. +1.9 KB raw / +0.7 KB gzip.

## Data freshness
0 drift: manali-chandigarh ₹9,999 · udaipur-2n ₹7,999 · corbett ₹14,500 · goa-weekend ₹8,499 · rajasthan-3n ₹12,999 · udaipur-kumbhalgarh ₹12,999 · glimpses-ladakh ₹24,500 (live pages = nz-data = price list). 66/69 trips priced; on request: ladakh-bike, women-kashmir, amarnath.

## Speed (Playwright lab, Pixel 7, 4× CPU, median of 3)
before FCP 936 / LCP 1,132 / TBT 315 / CLS 0.0009 / DOM 11,428 · after 460 / 708 / 165 / 0.0009 / 11,455. Swing is network noise; read as same range.

## Checks
PARITY PASS (links 2008→2009, headings 191, JSON-LD 4). Local + LIVE 1440 / Pixel 7: 0 page errors, 1 H1, overflow 0, keep-ids present (weather, sbx, tp-engine, sa-loader, webmcp, nz-data), tp-engine above fold + Plan my trip → /plan-your-trip/, Book Now popup, Himachal 22, View trip sheet with WhatsApp, 10 future tabs (Christmas hidden), min tap 44. Leads stubbed. Console: Tawk CORS only.

## Rollback
Queue https://suzutravels.com/index-nz-previous.html (= 483807ee) as index.html with --base e0678c6d3f8f66e8f80b6827b085056965fd2564adc855bb1747d6ab5a16af12 --backup index.html=index-nz-previous.html.

## Next
1. After 6 Jan #nz-ny hides itself; remove markup in Feb. 2. Same data-driven pricing for other typed rate lists (#nz-pop cards, #nz-pass tip). 3. Spiti hub "from ₹28,500" vs cheapest Spiti trip ₹22,499 — check archive. 4. Add Holi tab a cheaper option (Manali/Shimla ₹9,999×1.25).
