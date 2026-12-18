# Homepage Enhancement Agent: 18 Dec 2026 night run

- **Base** `7ee75e52762bf86173e58f17735ef0668ae4b7facfa35f76454165929380687e` (793,610 B) = Trip Planner v5.2 sync + Assistant v1.16 loader + review count 420.
- **LIVE 23:35 IST** `e00327db205a87ecab8eae89d15ae24a69074123d5c81cecc2c78036ad151cec` (829,498 B). Plain and ?nc SHA match. Backup index-nz-previous.html = base (verified).
- Releases `2026-12-18n-homepage-js` (3 hashed JS files) then `2026-12-18n-homepage`; both deployed on attempt 1.

## Changed
1. **#nz-lw "Take one day off, get four days away"** (after #nz-pop): 11 long weekends, 25 Dec 2026 to 26 Dec 2027. Day strip (holiday / optional / leave / weekend), peak or off-peak tag, up to 3 trips from nz-data at the rate for those dates (house rule x1.25), guides, WhatsApp with the dates filled in, .ics. Past breaks hide by IST date, so it takes over when #nz-ny hides on 7 Jan. The WhatsApp number is read from the page's bottom bar, not hard-coded.
2. **Wrong dates fixed** in the Toolkit festival tab (HTML + JS): Holi 22 -> 23 Mar 2027, Lohri 13 -> 14 Jan 2027. Republic Day added.
3. **WhatsApp buttons readable:** `.nz a{color:inherit}` painted the icon dark green on green on all 65 trip cards, the trip sheet and the Toolkit. Now white on #13793F.
4. **Trip sheet:** a later `.nz-qf` rule had removed the padding of the Duration/Starts boxes; restored. A trip opened from a long weekend uses that date's rate (new `nz-trip-date` event in the nature JS).
5. +31 Explore links to pages of 16-18 Dec. Quiz label "Browse all 63 trips" -> "Browse all trips" (there are 65).

## Holiday sources
DoPT O.M. F.No.12/2/2023-JCA, 16 July 2026, as reproduced by thepeoplesboard.com, govtemployeeshub.com and freepanchang.org (all agree; the dopt.gov.in PDF itself was not opened). Lohri 14 Jan: /lohri-2027/ (cites Drik Panchang: Sankranti 9:14 pm on 14 Jan); Prokerala also lists Sankranti on 15 Jan.

## Speed (Playwright lab, median of 5, local copies; Lighthouse is blocked by the host with 403)
| | LCP | long-task excess | CLS | DOM | KB |
|---|---|---|---|---|---|
| phone before | 716 ms | 343 ms | 0.0009 | 9,893 | 1,887 |
| phone after | 696 ms | 217 ms | 0.0009 | 10,638 | 1,855 |
| desktop before | 776 ms | 36 ms | 0.0068 | 9,881 | 2,039 |
| desktop after | 736 ms | 111 ms | 0.0068 | 10,626 | 2,045 |
Within noise, so read as "same". HTML gzip 148.9 -> 156.0 KB (+7). The page did not get faster tonight.

## Checks
- PARITY PASS: links 1657 -> 1706, headings 172 -> 185, json-ld 4 -> 4.
- Live, 1440 + Pixel 7: 0 page errors, 1 H1, overflow 0, planner opens, Book Now, Ladakh filter 6, sheet + WhatsApp, deep link, all 11 tabs, .ics, min tap 44. Dates simulated: 20 Dec banner flips to peak, 7 Jan New Year block hides, 27 Jan first tab = Holi. Only POST = suzu_track_click (stubbed). Desktop console: Tawk CORS, as before.
- Prices: 10 trips re-checked on their package pages, 0 drift. Itineraries not re-read.

## Open
- **WhatsApp number (Sushil):** 77 places on the homepage open 919816746566 since 17 Dec; the number shown and called is 70874 88961. Changed outside deploy-static. Left as found; confirmation pending.
- index.md not re-queued: rebuild only changes the date and drops the rating line.

## Rollback
Queue index-nz-previous.html bytes as index.html with `--base` = the LIVE SHA. The old JS files are still on the server.

## Next
1. DOM weight: build the long-weekend panels and Explore folds on demand, links kept crawlable.
2. After 6 Jan: Republic Day / snow row in place of #nz-ny.
3. Language hint near the top for non-English browsers.
