# Homepage Enhancement Agent — 9 Dec 2026 night run

## Summary
- **Live base:** `94932a66…1687` (915,173 B) = TP v4.3 sync b2b4cd74 + Google review count 417→418 (another lane, same size). First queue (`2026-12-09n-homepage`, base b2b4cd74) was refused by the deployer (live changed) → rebuilt on 94932a66 and re-queued.
- **Deploy: LIVE.** deploy-static `2026-12-09n2-homepage`, `deployed` 17:52:54 UTC (23:22 IST), exit 0. Plain + `?nc` SHA = after. Server backup `index-nz-previous.html` = 94932a66 (verified).
- **New tonight (`enh-2026-12-09.py` + 1 CSS line):**
  1. **+27 Explore links** to pages updated 7–9 Dec (incl. the whole CEO 9 Dec "link INTO" list). All checked tonight: 200, index, self-canonical.
     - Himachal 118→120: trip with parents & seniors, Kasol in January · Activities 94→96: Anjani Mahadev trek, Rahala waterfall · Peaks 57→59: Bandarpunch, Bhagirathi peaks · Kashmir/Ladakh 39→40: Umling La · Temples 79→85: places to visit in Varanasi, Assi Ghat, Manikarnika Ghat, Mahalaxmi Kolhapur, Himachal temples, Uttarakhand tourist places · Overseas 141→144: Ellora/Ajanta timings, Kala Ghoda 2027, Mumbai in January · Kerala & Rajasthan 66→68: Thekkady boating, Rajasthan itinerary 7 days · Goa & South 15→18: Goa in February, Andaman trip cost, Lakshadweep trip cost · East/NE 12→16: Tawang in December, Arunachal ILP, Odisha, Sundarbans · Cabs 72→74: Shimla–Delhi taxi, Kasol taxi.
     - Skipped: category archives, /india-trip-planner/, 2 long-slug AI posts (wellness, tropical honeymoon packing), budget-honeymoon post (no clear fold).
  2. **A11y (roadmap 7), axe-core 4.10 on the whole nz/tp/sbx layer, folds open:** only real failure = Himachal-vs-Kashmir **Kashmir card** labels + Hindi name in lagoon #0B9A8D on white (3.49:1). Added to `nz-hk-css`: `#nz-hk-ks h3 span, dt, .nz-hk-ch a:hover {color:#08776D}` → 5.43:1. Border stays lagoon. Remaining: `region` landmark notes on sbx (moderate, sbx lane, known).
- **Data freshness (6 trips): 0 drift** — shimla-manali-chandigarh ₹12,499 6D/5N · shimla-manali-delhi ₹14,499 6D/5N · attractive-manali-delhi ₹14,999 5D/4N · chandigarh-shimla ₹9,499 4D/3N · magical-kashmir ₹16,999 6D/5N · kinnaur-sangla-chitkul ₹24,999 7D/6N.
- New package guide pages /goa-tour-package-from-delhi/, /kerala-tour-package-from-delhi/, /jaipur-tour-package/ publish no own package rate (Kerala points to the existing ₹22,500 honeymoon trip) → not added as explorer trips.

## Speed (Lighthouse still 403 via sandbox proxy; lab instead — Pixel 7, 4× CPU, local routed copy, load + 6 s, 2 runs)
- before LCP 724 / 628 ms · CLS 0.001 · long-task excess 199 / 223 ms · DOM 8,540
- after  LCP 508 / 744 ms · CLS 0.001 · 177 / 288 ms · DOM 8,594 → same range.
- Size +2.7 KB raw / +0.5 KB gzip (199,797 → 200,300 B). No new requests, nothing above the fold.

## SHAs
- refused base `b2b4cd7479f5a11f4c305b545883d2a2e778ea8a5c8766ba545b036bc062c7c9` → after 758491a4… (not deployed)
- live base `94932a663615cdf482454631a98cb7f70637b34a307e29d9152f85453d2d1687`
- after/LIVE `c743cd7847fd5d1709fe1619864d3cbd5f320e4bee865f3bb52b1aae247c239b` (917,879 B)
- Present 1×: #tp-engine, #himachal-weather, nzw-js, #sbx, sbx-js, #nz-data, #nz-pop, #nz-ny, #nz-head-css, #nz-webmcp-js; nzw-chip 3→3; 1 H1. index.md not rebuilt (no trip/price/menu change).

## Parity
```
PARITY PASS
  - size 915173 -> 917879 bytes
  - links 1339 -> 1366, headings 179 -> 179, json-ld 5 -> 5
```

## Tests (Playwright; SW blocked; sendBeacon + admin-ajax POST stubbed — 0 real leads)
Local (b2b4 build) and again on LIVE c743cd78 — identical:
| Check | 1440 | Pixel 7 |
|---|---|---|
| Page errors / H1 / overflow (load, end) | 0 / 1 / 0 / 0 | 0 / 1 / 0 / 0 |
| #tp-engine above fold; Plan my trip → /plan-your-trip/?embed=1… | ✅ 463 | ✅ 292 |
| Book Now → #hero-search form | ✅ | ✅ |
| Region Ladakh → 6 trips; sheet + #trip- hash + 1 WhatsApp + permits block | ✅ | ✅ |
| 6 sample new links present 1× | ✅ | ✅ |
| East/NE fold opens: 16 links, min tap 44 px | ✅ | ✅ |
| Kashmir card dt colour rgb(8,119,109) | ✅ | ✅ |
verify_live: 0 page errors, 0 4xx on suzutravels.com; only console error = embed.tawk.to CORS from the sandbox (third-party, legacy lane).

## Rollback
Fetch `https://suzutravels.com/index-nz-previous.html?nc=<rand>` (= 94932a66) and queue it as index.html with `--base c743cd7847fd5d1709fe1619864d3cbd5f320e4bee865f3bb52b1aae247c239b --backup index.html=index-nz-previous.html`.

## Next ideas
1. After 6 Jan: replace #nz-ny with a Republic Day / Jan–Feb snow block (or remove it).
2. Sikkim / Andaman / Lakshadweep trips in the explorer once their package pages publish a rate (CEO money gaps).
3. Explore links for pages with lastmod ≥ 9 Dec 18:00 (next run).
4. 20 Dec: check #nz-sb flips to the peak phase copy on the live page.
