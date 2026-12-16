# Homepage Enhancement Agent — 16 Dec 2026 night run

- **Base:** `e60af485…` (768,670 B) = Trip Planner v5.0 sync. **Deploy: LIVE**, 23:40 IST.
  - `2026-12-16n-homepage-fonts`: attempt 1 failed on the GitHub runner ("Network is unreachable"); workflow 389820793 re-dispatched once → deployed 18:09:24 UTC.
  - `2026-12-16n-homepage`: attempt 1, deployed 18:10:17 UTC. Plain + ?nc SHA = after. `index-nz-previous.html` = e60af485 (verified).

## New
1. **#nz-lang "India guides in your language"**: 94 links in 9 folds (de 16, fr 17, es 11, it 11, ru 16, he 16 RTL, pt 4, nl 2, ms 1). None had a homepage link. Chip "Guides in 9 languages" in the Explore head. A 5-line script opens the fold matching the browser language (tested de-DE, he-IL; en-IN opens none).
2. **Tiro Devanagari self-hosted subset** in /nz/fonts/ (34.3 + 9.8 KB), replaces the Google Fonts CSS + 2 files. All base letters + common conjuncts; 1,567 test words shape identically to the original. To rebuild: mkfont2.py. A rare conjunct outside the set would show a visible halant, so re-run it if unusual Hindi words are added in a --nz-deva element.
3. **+126 Explore links** (pages of 30 Oct – 16 Dec) incl. 2 new folds: Kashmir & Ladakh month by month (14), Best time to visit (12). #nz-pop: Sikkim + Mount Abu cards (no Suzu rate on their pages → Price on request), 4 package pills.
   All 226 new URLs: 200, index, self-canonical.
4. **Freshness:** 12 #nz-pop rates re-checked (date now 16 Dec); 5 nz-data trip prices: shimla-manali-delhi 14,499, kashmir-vaishnodevi 17,499, unforgettable-himachal 29,999, spiti-full 38,500, do-dham-badrinath 22,999. 0 price drift. Itineraries not re-read in full.

## Speed (Playwright lab, local copy; Lighthouse not run)
- Fonts: desktop 223 → 143 KB, phone 181 → 143 KB. HTML gzip 143.8 → 148.4 KB (+4.6).
- Phone, 4x CPU, 7 runs each, median: LCP 768 → 692 ms, FCP 360 → 316 ms, long-task excess 343 → 457 ms (range 141–612 vs 168–1,137, too noisy to call). CLS 0.0009 → 0.0009. Read as "same, with lighter fonts".

## Checks
- PARITY PASS: 768,670 → 792,321 B, links 1430 → 1657, headings 171 → 172, json-ld 4 → 4.
- Live 1440 + Pixel 7: 0 page errors, 1 H1, overflow 0, #tp-engine above fold + planner opens, Book Now, Ladakh filter 6, sheet + WhatsApp, min tap 44. Only POST = suzu_track_click (stubbed). Desktop console: Tawk CORS, third-party, as before.
- verify.js here replaces verify_live.js (the old film checks do not apply with #tp-engine).
- `nzw-chip` markup was already absent from the base HTML tonight (CSS/JS for it remain); widget #himachal-weather + nzw-js present. Not removed by this run. Next run: find out when it went.
- index.md: content unchanged by this release → not queued (live twin still has the old 419-review line).

## SHAs
- before `e60af4852a81b2053d494deabaa5a83a9f8b19420e819a01a6f165428770df77`
- after/LIVE `99917485361f71973220130b83f3f8a262331338a3d913bab9f04caaaa79c189`

## Rollback
Queue index-nz-previous.html bytes (= before) as index.html with `--base` = after SHA. Fonts can stay.

## Next
1. 20 Dec: confirm #nz-sb flips to peak copy. After 6 Jan: swap #nz-ny for Republic Day / Jan–Feb snow.
2. Language hint near the top for non-English browsers (no layout shift).
3. DOM weight: lazy-render Explore folds, links kept crawlable.
