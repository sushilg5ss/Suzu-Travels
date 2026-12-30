# Homepage run 30 Dec 2026 — LIVE 23:23 IST
- Base 73a2a264d73d7874b06e18ffe08b024e32de9d099b1fef18501985de42bc5643 (918,303 B) = Trip Planner v6.4 sync (2026-12-30c-homepage). Nothing queued. Built on live.
- deploy-static `2026-12-30n-homepage` deployed 17:53:25 UTC, attempt 1, exit 0. Live = after ba785379cf8108bf17152160ab7d6a08b0c3aded2fca33de8dea590a10ca7680 (934,094 B), plain + ?nc. index-nz-previous.html = 73a2a264 (verified).

## Changed (enh-2026-12-30.py + links.py)
1. Internal links: 170 pages published 24–30 Dec had no homepage link. Each checked tonight (curl: 200, index, self-canonical): 168 OK, 2 skipped (india-tours/tours-to-india-from-australia/ and -usa/ canonicalise to india-tour-packages-from-australia/usa, which are already linked). Added into the existing #nz-explore folds: Temple/Char Dham +22 (incl. Karwa Chauth, Raksha Bandhan, Holi, Janmashtami, Ramadan 2027, Jain yatras), overseas guests +20, Kerala & Rajasthan +17, North/West/Central +16, Goa & South +15, East/NE +10, activities +9 (Baralacha La, Kamru Fort, Bangoru, Haripurdhar, Solan, Sadhupul, Kullu, skiing, adventure tours), Himachal +8, peaks +7, cabs +7, countries +2, Kashmir +1. NEW fold "India basics: food, culture, wildlife & trains" (34) in the Goa/Kerala/Rajasthan card, so the 297-link overseas list does not grow further. Fold counts updated. Links 2,009 → 2,177.
2. #nz-pop: Spiti Valley card "from ₹28,500" → "from ₹22,499" — the Spiti archive lists the Short Circuit trip, whose live page says From ₹22,499 (= nz-data). Closes 28n idea 3. "checked 25 Dec" → "checked 30 Dec" (all 12 cards re-checked tonight).
- No CSS/JS change, no new request. +15.8 KB raw / +2.9 KB gzip; new links sit inside closed <details>.

## Data freshness (live pages tonight)
0 drift on 12 #nz-pop rates (Leh ₹24,500 = Glimpses of Ladakh + 6-day bike package pages; archive prints no prices) and 6 nz-data trips: spiti-short ₹22,499 · spiti-full ₹38,500 · winter-spiti ₹28,500 · kashmir-ladakh ₹52,500 · manali-leh-srinagar ₹38,500 · ladakh-bike-6 ₹24,500.

## Speed (Playwright lab, Pixel 7, 4× CPU, median of 3, same local route)
before FCP 860 / LCP 860 / TBT 272 / CLS 0.0009 / DOM 11,420 · after 660 / 852 / 125 / 0.0009 / 11,760. Same range (noise). Lighthouse CLI gets 403 bot-protection on live; not used.

## Checks
PARITY PASS (links 2009→2177, headings 191, JSON-LD 4). Weather/sbx/tp-engine blocks present (nzw-css/sbx-css live in /nz/home-head css since 5 Dec; nzw-chip markup absent before too). Local + LIVE 1440 / Pixel 7: 0 page errors, 1 H1, overflow 0, tp-engine above fold + Plan my trip → /plan-your-trip/, Book Now popup, Himachal 22, View trip sheet ₹15,624 (peak ×1.25) + WhatsApp, new fold 34 links visible, tap 44 px. Leads stubbed. Console: Tawk CORS only.

## Rollback
Queue https://suzutravels.com/index-nz-previous.html (= 73a2a264) as index.html with --base ba785379cf8108bf17152160ab7d6a08b0c3aded2fca33de8dea590a10ca7680 --backup index.html=index-nz-previous.html.

## Next
1. After 6 Jan #nz-ny hides itself; remove markup in Feb. 2. Overseas fold is 317 links — split by theme (visa/arrival, cities, wildlife). 3. Data-driven pricing for #nz-pass tip. 4. Holi tab cheaper option.
